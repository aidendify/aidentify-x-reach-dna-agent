# Overview — X Reach DNA Agent

## Problem
Native analytics and SaaS tools show charts. They rarely answer: *on my account, which format × length × topic × hour wins after outliers are tamed — and what should I write next?*

## Solution
1. **Import** your posts (CSV).  
2. **Analyze** locally for medians and percentile bands.  
3. **Summarize** with the reach-analyst skill.  
4. **Draft** with the draft-from-winners skill (each draft cites source posts).  
5. **You** post manually after edit.

## Core stats we care about
- **Median** impressions (robust center)  
- **p25–p75** band (typical range)  
- Mean only as secondary (skewed by virals)  
- Engagement sum: likes + replies + reposts + bookmarks  

## Length buckets
| Bucket | Chars |
|--------|-------|
| ≤80 | punchy |
| 81–160 | short-form sweet spot often |
| 161–280 | full single |
| 281+ | long / thread body |

## Formats
`single` · `thread` · `with_media` · `reply` · `quote`

## Workflow diagram
```
CSV export → analyze_reach.py → dna-report.md + top_posts.json
                                      ↓
                         reach-analyst skill (summary)
                                      ↓
                      draft-from-winners skill (N drafts)
                                      ↓
                         human edit → post on X
```
