# Metrics glossary

| Metric | Meaning | Notes |
|--------|---------|--------|
| Impressions / views | How many times the post was shown | Primary reach proxy |
| Likes | Positive taps | Easy to game; pair with others |
| Replies | Conversation | High signal for distribution |
| Reposts | Amplification | |
| Bookmarks | Save-for-later | Often correlates with “useful” |
| Profile clicks | Interest in you | Funnel-ish |
| Engagement (pack) | likes+replies+reposts+bookmarks | Simple composite |
| Median | 50th percentile | Prefer over mean |
| p25 / p75 | Interquartile band | “Typical” range |
| Top quartile | impressions ≥ overall p75 | Draft fuel set |

## Why not only averages?
One 50k-impression outlier can make “average” look like success when most posts sit at 400. Medians and bands keep you honest.

## Hour and weekday
Derived from `created_at` as stored in the CSV. Convert to your local timezone *before* import if the export is UTC and you care about local posting clocks.
