#!/usr/bin/env python3
"""
X Reach DNA analyzer — local, read-only.

Loads a posts CSV and writes:
  - dna-report.md  (human summary + tables)
  - dna-stats.json (machine-readable medians, percentiles, distributions)
  - top_posts.json (top quartile by impressions)

Stdlib only. No network. No posting.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any


LENGTH_BUCKETS = [
    (0, 80, "≤80"),
    (81, 160, "81–160"),
    (161, 280, "161–280"),
    (281, 10_000_000, "281+"),
]


def percentile(sorted_vals: list[float], p: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return float(sorted_vals[0])
    k = (len(sorted_vals) - 1) * (p / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return float(sorted_vals[int(k)])
    return float(sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f))


def summary_stats(vals: list[float]) -> dict[str, float]:
    if not vals:
        return {"n": 0, "median": 0, "p25": 0, "p75": 0, "mean": 0, "min": 0, "max": 0}
    s = sorted(vals)
    return {
        "n": len(s),
        "median": percentile(s, 50),
        "p25": percentile(s, 25),
        "p75": percentile(s, 75),
        "mean": statistics.fmean(s),
        "min": s[0],
        "max": s[-1],
    }


def length_bucket(n: int) -> str:
    for lo, hi, label in LENGTH_BUCKETS:
        if lo <= n <= hi:
            return label
    return "281+"


def parse_dt(s: str) -> datetime | None:
    s = (s or "").strip()
    if not s:
        return None
    for fmt in (
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%d %H:%M:%S%z",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%d",
        "%m/%d/%Y %H:%M",
        "%Y-%m-%d %H:%M:%S",
    ):
        try:
            if fmt.endswith("Z"):
                return datetime.strptime(s.replace("+00:00", "Z"), "%Y-%m-%dT%H:%M:%SZ")
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        return None


def to_int(x: Any, default: int = 0) -> int:
    try:
        if x is None or x == "":
            return default
        return int(float(x))
    except (TypeError, ValueError):
        return default


def load_posts(path: Path) -> list[dict[str, Any]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = []
        for r in reader:
            text = (r.get("text") or r.get("full_text") or "").strip()
            impressions = to_int(r.get("impressions") or r.get("views") or r.get("impression_count"))
            likes = to_int(r.get("likes") or r.get("favorite_count") or r.get("like_count"))
            replies = to_int(r.get("replies") or r.get("reply_count"))
            reposts = to_int(r.get("reposts") or r.get("retweets") or r.get("retweet_count"))
            bookmarks = to_int(r.get("bookmarks") or r.get("bookmark_count"))
            profile_clicks = to_int(r.get("profile_clicks") or r.get("user_profile_clicks"))
            char_count = to_int(r.get("char_count"), default=len(text))
            fmt = (r.get("format") or "").strip().lower()
            if not fmt:
                if str(r.get("is_reply", "")).lower() in ("1", "true", "yes"):
                    fmt = "reply"
                elif str(r.get("has_media", "")).lower() in ("1", "true", "yes"):
                    fmt = "with_media"
                elif char_count > 280 or (r.get("thread_id") or "").strip():
                    fmt = "thread"
                else:
                    fmt = "single"
            dt = parse_dt(r.get("created_at") or r.get("date") or r.get("timestamp") or "")
            topic = (r.get("topic_hint") or r.get("topic") or "").strip()
            hashtags = (r.get("hashtags") or "").replace("#", " ").replace(",", " ")
            rows.append(
                {
                    "post_id": r.get("post_id") or r.get("id") or r.get("tweet_id") or "",
                    "created_at": dt.isoformat() if dt else "",
                    "text": text,
                    "format": fmt,
                    "char_count": char_count,
                    "length_bucket": length_bucket(char_count),
                    "impressions": impressions,
                    "likes": likes,
                    "replies": replies,
                    "reposts": reposts,
                    "bookmarks": bookmarks,
                    "profile_clicks": profile_clicks,
                    "engagement": likes + replies + reposts + bookmarks,
                    "hour": dt.hour if dt else None,
                    "weekday": dt.strftime("%a") if dt else None,
                    "weekday_i": dt.weekday() if dt else None,
                    "topic": topic,
                    "hashtags": hashtags,
                }
            )
        return rows


def group_metric(posts: list[dict], key_fn, metric: str = "impressions") -> dict[str, dict]:
    buckets: dict[str, list[float]] = defaultdict(list)
    for p in posts:
        k = key_fn(p)
        if k is None or k == "":
            k = "unknown"
        buckets[str(k)].append(float(p[metric]))
    return {
        k: summary_stats(v)
        for k, v in sorted(buckets.items(), key=lambda kv: -sum(kv[1]) if kv[1] else 0)
    }


def rank_groups(stats_map: dict[str, dict], min_n: int = 2) -> list[tuple[str, dict]]:
    items = [(k, v) for k, v in stats_map.items() if v.get("n", 0) >= min_n]
    items.sort(key=lambda kv: kv[1].get("median", 0), reverse=True)
    return items


def infer_topics(posts: list[dict], top_k: int = 12) -> None:
    """Fill empty topic from hashtag/keyword heuristic."""
    stop = {
        "the", "a", "an", "and", "or", "to", "of", "in", "on", "for", "with", "is", "it",
        "this", "that", "you", "your", "we", "our", "my", "at", "as", "be", "from", "are",
    }
    for p in posts:
        if p["topic"]:
            continue
        tokens = []
        for part in (p["hashtags"] + " " + p["text"][:120]).lower().split():
            t = "".join(c for c in part if c.isalnum() or c == "_")
            if len(t) >= 4 and t not in stop:
                tokens.append(t)
        p["topic"] = tokens[0] if tokens else "untagged"


def analyze(posts: list[dict]) -> dict[str, Any]:
    infer_topics(posts)
    imps = [float(p["impressions"]) for p in posts]
    engs = [float(p["engagement"]) for p in posts]
    overall = {
        "posts": len(posts),
        "impressions": summary_stats(imps),
        "engagement": summary_stats(engs),
    }
    p75 = overall["impressions"]["p75"]
    top = [p for p in posts if p["impressions"] >= p75 and p75 > 0]
    if not top and posts:
        top = sorted(posts, key=lambda p: p["impressions"], reverse=True)[: max(1, len(posts) // 4)]

    by_format = group_metric(posts, lambda p: p["format"])
    by_length = group_metric(posts, lambda p: p["length_bucket"])
    by_hour = group_metric(posts, lambda p: p["hour"] if p["hour"] is not None else "unknown")
    by_weekday = group_metric(posts, lambda p: p["weekday"] or "unknown")
    by_topic = group_metric(posts, lambda p: p["topic"] or "untagged")

    # format distribution counts
    fmt_counts = Counter(p["format"] for p in posts)
    length_counts = Counter(p["length_bucket"] for p in posts)

    return {
        "overall": overall,
        "top_quartile_threshold_impressions": p75,
        "top_posts": sorted(top, key=lambda p: p["impressions"], reverse=True),
        "by_format": by_format,
        "by_length": by_length,
        "by_hour": by_hour,
        "by_weekday": by_weekday,
        "by_topic": by_topic,
        "format_counts": dict(fmt_counts),
        "length_counts": dict(length_counts),
        "rank_format": rank_groups(by_format),
        "rank_length": rank_groups(by_length),
        "rank_hour": rank_groups(by_hour, min_n=1),
        "rank_weekday": rank_groups(by_weekday, min_n=1),
        "rank_topic": rank_groups(by_topic, min_n=1),
    }


def md_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for r in rows:
        lines.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(lines)


def fmt_stat(s: dict) -> str:
    if not s or s.get("n", 0) == 0:
        return "—"
    return f"n={s['n']} · med {s['median']:.0f} · p25–p75 {s['p25']:.0f}–{s['p75']:.0f} · mean {s['mean']:.0f}"


def write_report(result: dict, out_md: Path, account_label: str) -> None:
    o = result["overall"]
    lines = [
        f"# X Reach DNA Report — {account_label}",
        "",
        f"_Generated locally by analyze_reach.py. Read-only. Not affiliated with X Corp._",
        "",
        "## Snapshot",
        "",
        f"- **Posts analyzed**: {o['posts']}",
        f"- **Impressions**: {fmt_stat(o['impressions'])}",
        f"- **Engagement (likes+replies+reposts+bookmarks)**: {fmt_stat(o['engagement'])}",
        f"- **Top-quartile impressions threshold (p75)**: {result['top_quartile_threshold_impressions']:.0f}",
        "",
        "## What works (plain language)",
        "",
    ]
    # auto bullets from ranks
    if result["rank_format"]:
        best_f, bs = result["rank_format"][0]
        lines.append(
            f"- **Best format by median impressions**: `{best_f}` ({fmt_stat(bs)})."
        )
    if result["rank_length"]:
        best_l, ls = result["rank_length"][0]
        lines.append(
            f"- **Best length bucket**: `{best_l}` chars ({fmt_stat(ls)})."
        )
    if result["rank_hour"]:
        best_h, hs = result["rank_hour"][0]
        lines.append(
            f"- **Best hour (local/CSV timezone as stored)**: `{best_h}:00` ({fmt_stat(hs)})."
        )
    if result["rank_weekday"]:
        best_d, ds = result["rank_weekday"][0]
        lines.append(
            f"- **Best weekday**: `{best_d}` ({fmt_stat(ds)})."
        )
    if result["rank_topic"]:
        best_t, ts = result["rank_topic"][0]
        lines.append(
            f"- **Strongest topic cluster**: `{best_t}` ({fmt_stat(ts)})."
        )
    lines += [
        "",
        "> Medians beat means when one viral post skews the average. Compare **p25–p75** bands, not just peaks.",
        "",
        "## Distributions — format",
        "",
        md_table(
            ["format", "n", "median imp", "p25", "p75", "mean"],
            [
                [k, int(v["n"]), f"{v['median']:.0f}", f"{v['p25']:.0f}", f"{v['p75']:.0f}", f"{v['mean']:.0f}"]
                for k, v in result["rank_format"]
            ]
            or [["—", 0, "—", "—", "—", "—"]],
        ),
        "",
        "## Distributions — length",
        "",
        md_table(
            ["length", "n", "median imp", "p25", "p75", "mean"],
            [
                [k, int(v["n"]), f"{v['median']:.0f}", f"{v['p25']:.0f}", f"{v['p75']:.0f}", f"{v['mean']:.0f}"]
                for k, v in result["rank_length"]
            ],
        ),
        "",
        "## Distributions — hour of day",
        "",
        md_table(
            ["hour", "n", "median imp", "p25", "p75"],
            [
                [k, int(v["n"]), f"{v['median']:.0f}", f"{v['p25']:.0f}", f"{v['p75']:.0f}"]
                for k, v in result["rank_hour"][:12]
            ],
        ),
        "",
        "## Distributions — weekday",
        "",
        md_table(
            ["weekday", "n", "median imp", "p25", "p75"],
            [
                [k, int(v["n"]), f"{v['median']:.0f}", f"{v['p25']:.0f}", f"{v['p75']:.0f}"]
                for k, v in result["rank_weekday"]
            ],
        ),
        "",
        "## Topics (heuristic clusters)",
        "",
        md_table(
            ["topic", "n", "median imp", "p25", "p75"],
            [
                [k, int(v["n"]), f"{v['median']:.0f}", f"{v['p25']:.0f}", f"{v['p75']:.0f}"]
                for k, v in result["rank_topic"][:15]
            ],
        ),
        "",
        "## Top-quartile posts (draft fuel)",
        "",
    ]
    for i, p in enumerate(result["top_posts"][:15], 1):
        snippet = (p["text"][:140] + "…") if len(p["text"]) > 140 else p["text"]
        lines.append(
            f"{i}. **{p['impressions']} imp** · {p['format']} · {p['length_bucket']} chars · "
            f"{p.get('weekday') or '?'} {p.get('hour') if p.get('hour') is not None else '?'}h · "
            f"`{p.get('topic')}`  \n   {snippet}"
        )
    lines += [
        "",
        "## Next experiments",
        "",
        "1. Post 3 pieces in your **best length × format** combo at your **best two hours**.",
        "2. Hold topic constant; vary only length — or hold length; vary hour.",
        "3. Log results in `templates/experiment-log.md`.",
        "4. Run `draft-from-winners` skill on the top-quartile list — human-approve before posting.",
        "",
        "---",
        "",
        "*AIdentify · X Reach DNA Agent*",
        "",
    ]
    out_md.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Analyze own X post CSV (read-only)")
    ap.add_argument("--input", "-i", required=True, help="Path to posts CSV")
    ap.add_argument("--out", "-o", required=True, help="Output directory")
    ap.add_argument("--account", default="my-account", help="Label for report title")
    args = ap.parse_args()

    inp = Path(args.input)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    if not inp.exists():
        print(f"ERROR: input not found: {inp}")
        return 1

    posts = load_posts(inp)
    if not posts:
        print("ERROR: no posts loaded")
        return 1

    result = analyze(posts)
    # serializable top posts
    top_ser = []
    for p in result["top_posts"]:
        top_ser.append({k: p[k] for k in p if k != ""})
    stats = {
        "account": args.account,
        "overall": result["overall"],
        "top_quartile_threshold_impressions": result["top_quartile_threshold_impressions"],
        "by_format": result["by_format"],
        "by_length": result["by_length"],
        "by_hour": result["by_hour"],
        "by_weekday": result["by_weekday"],
        "by_topic": result["by_topic"],
        "format_counts": result["format_counts"],
        "length_counts": result["length_counts"],
    }
    (out / "dna-stats.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")
    (out / "top_posts.json").write_text(json.dumps(top_ser, indent=2), encoding="utf-8")
    write_report(result, out / "dna-report.md", args.account)

    print(f"OK: {len(posts)} posts → {out}/")
    print(f"  dna-report.md")
    print(f"  dna-stats.json")
    print(f"  top_posts.json")
    print(f"Impressions median={stats['overall']['impressions']['median']:.0f} "
          f"p75={stats['overall']['impressions']['p75']:.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
