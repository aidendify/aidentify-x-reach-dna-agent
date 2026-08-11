# Weekly DNA Review Skill

**Role**: 20-minute weekly loop  
**Cadence**: weekly  
**Inputs**: new CSV rows or last 7 days metrics + prior `dna-stats.json`  
**Output**: `weekly-review-YYYY-MM-DD.md`  

## Process
1. Re-run `analyze_reach.py` on rolling 28–90 days if available.  
2. Diff medians vs last week (format/length/hour).  
3. Score last week’s experiments from `experiment-log.md`.  
4. Pick next week’s **one** primary bet (e.g. “81–160 singles at 13–15h”).  
5. Queue 5 draft slots via draft-from-winners.  

## Rubric
- One primary bet only (focus)  
- Keep/kill list ≤5 bullets  
- No fake engagement numbers  

## Done when
Weekly MD written and draft batch path noted.  
