# Reach Analyst Skill

**Role**: Turn DNA stats into a clear operator briefing  
**Inputs**: `dna-report.md` and/or `dna-stats.json` + optional `top_posts.json`  
**Output**: Executive summary (≤400 words) + 5 actionable rules  

## Process
1. Read overall median and p25–p75 for impressions. Note if mean ≫ median (outlier regime).  
2. Rank formats/lengths/hours/topics by **median**, ignore n<2 unless overall sample <20.  
3. List 3 patterns that show up in ≥3 top-quartile posts.  
4. List 2 anti-patterns (bottom buckets with enough n).  
5. Propose 3 experiments (one variable each).  

## Rubric
- No invented metrics  
- Prefer median language over “average”  
- Cite bucket labels and n  
- No guaranteed growth claims  

## Failure
- Missing impressions → stop and ask for CSV fix  
- Empty top posts → widen window or check zeros  

## Kaizen
After user posts for 2 weeks, re-run analyzer and diff rules.  
