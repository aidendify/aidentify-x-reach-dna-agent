# CSV schema

## Required
| Column | Type | Description |
|--------|------|-------------|
| text | string | Post body |
| impressions | int | Reach/views (alias: views, impression_count) |

## Strongly recommended
| Column | Type | Description |
|--------|------|-------------|
| created_at | ISO8601 or `YYYY-MM-DD HH:MM:SS` | For hour/weekday |
| likes | int | |
| replies | int | |
| reposts | int | alias: retweets |
| bookmarks | int | |
| format | enum | single, thread, with_media, reply, quote |

## Optional
| Column | Type | Description |
|--------|------|-------------|
| post_id | string | Stable id |
| char_count | int | Else len(text) |
| hashtags | string | space or comma separated |
| topic_hint | string | Your label (best quality topics) |
| profile_clicks | int | |
| is_reply | bool | |
| has_media | bool | |
| thread_id | string | Groups thread posts |

See `data/sample_posts.csv` for a complete example.
