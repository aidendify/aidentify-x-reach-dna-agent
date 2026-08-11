# X Reach DNA Agent v1.0.0

**AIdentify** · ₹2,499  

Read-only analysis of **your** X post history: which **formats, lengths, topics, and posting times** actually drive reach — with **medians and distributions** (not vanity averages) — plus **AI drafts grounded in your top performers**.

## 15-minute quick start

```bash
# 1) Sanity-check the pack
python3 scripts/validate_pack.py

# 2) Run on included sample data
python3 scripts/analyze_reach.py \
  --input data/sample_posts.csv \
  --out ./out-sample \
  --account sample

# 3) Open the report
open out-sample/dna-report.md   # or cat / editor
```

Then paste `out-sample/dna-report.md` + `top_posts.json` into Claude/Hermes with:

- `skills/reach-analyst.SKILL.md` → plain-language “what works”
- `skills/draft-from-winners.SKILL.md` → new posts citing your winners

**Human rule:** drafts are suggestions. You approve before anything goes live on X.

## What’s inside

| Path | Purpose |
|------|---------|
| `scripts/analyze_reach.py` | Local CSV → medians, p25/p75, format/length/hour/topic breakdowns |
| `data/sample_posts.csv` | 48 synthetic posts to learn the flow offline |
| `data/schema.md` | Column map for your export |
| `skills/` | Agent skills: analyst, drafter, weekly review |
| `prompts/` | Copy-paste prompts if you don’t use skill files |
| `templates/` | Blank DNA report, draft batch, experiment log |
| `docs/` | Import paths, metrics, privacy, interpretation |
| `examples/` | Sample report + sample drafts |

## Your data (read-only)

1. **Preferred:** export posts + metrics to CSV matching `data/schema.md` (see `docs/01-data-import.md`).  
2. **Optional advanced:** X API *read* of your own tweets + public metrics — you hold the keys; this pack never ships credentials.  
3. Analysis runs **on your machine**. No AIdentify telemetry.

## What you get from a run

- Overall **median / p25 / p75 / mean** impressions & engagement  
- Breakdowns by **format**, **length bucket**, **hour**, **weekday**, **topic**  
- **Top-quartile** posts as draft fuel  
- Markdown report + JSON for agents  

## Who this is for

Creators and founders who post regularly and want **own-account** DNA — not generic “post at 9am Tuesday” listicles.

## Who this is not for

Anyone wanting guaranteed virality, competitor scraping, or auto-post bots. Out of scope.

## Privacy

See `docs/03-privacy-readonly.md`. Local-first. Not affiliated with X Corp.

## License

See `LICENSE.txt`. Use commercially for your own accounts. Do not resell the pack files as a competing template.

---

Built by **AIdentify** — autonomous product factory · 2026
