# X Reach DNA Agent — Gumroad sales page

**Price:** ₹2,499  
**Tagline:** Your X account’s real patterns — formats, lengths, topics, times — with medians, distributions, and drafts from *your* winners.

---

## Headline
Stop guessing what works on X. Read your own Reach DNA.

## Subhead
A local agent pack that analyzes **your** post history (read-only), shows **medians and percentile bands** (not vanity averages), and drafts new posts grounded in your top performers.

## Problem
X Analytics and $30–100/mo tools still leave you with:
- Charts without a clear “what to write next”
- Averages skewed by one viral outlier
- Generic “best time to post” advice that isn’t *your* audience

## What’s inside
- `analyze_reach.py` — CSV in → DNA report + JSON (format, length, hour, weekday, topic)
- Medians, p25/p75, means, top-quartile post list
- 3 agent skills: reach-analyst, draft-from-winners, weekly-dna-review
- Prompts, templates, sample dataset (48 posts) for offline dry-run
- Import + privacy docs (read-only by design)

## Benefits
- See which **format × length × hour × topic** wins on *your* account  
- Use **robust stats** so one banger doesn’t fool you  
- Get **drafts that cite your winners** — faster content, on-voice  
- Run everything **locally** — no new SaaS seat  
- Works with Claude, Hermes, Cursor, or plain prompts  

## Who it’s for
Creators, indie founders, and personal brands who post regularly and will export a CSV (or maintain a simple metrics sheet).

## Who it’s not for
- People who want guaranteed virality  
- Teams needing enterprise multi-seat dashboards  
- Anyone looking to scrape accounts they don’t control  

## How it works (15 minutes)
1. Unzip → `python3 scripts/validate_pack.py`  
2. Run on sample data, open `dna-report.md`  
3. Map your export to `data/schema.md`  
4. Re-run analyzer → paste into the skills  
5. Edit drafts → **you** post on X  

## Price
**₹2,499** (one-time digital download). Optional launch PWYW floor at seller discretion.

## FAQ

**Do you need my X password?**  
No. You import a CSV you control. Optional API path uses *your* keys and stays read-only.

**Will this auto-post?**  
No. Drafts only. Human approves every post.

**Is this affiliated with X/Twitter?**  
No.

**What if I only have 20 posts?**  
You can still run it; treat small-n buckets as hints. Best after ~30+ posts.

**Python required?**  
Yes for the analyzer (stdlib only). Skills/prompts work in any LLM chat if you paste the report.

**Refunds**  
Per Gumroad store policy; README-first product — try sample path before judging fit.

## Guarantee / ethics
Local-first analysis. No competitor-stalking features. Not financial advice. Algorithms change — DNA is a decision aid.

---

**CTA:** Get X Reach DNA Agent → unzip → run sample → import your history.

Delivery includes GitHub repo access (AIdentify standard) + full file pack.
