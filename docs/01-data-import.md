# Data import (read-only)

## Goal
Get a CSV of **your** posts with metrics. Never ask the pack to post, delete, or DM.

## Path A — Manual / export (recommended for v1)

1. Pull your post list + metrics from X Analytics export, a scheduler export, or a spreadsheet you maintain.  
2. Map columns to `data/schema.md`.  
3. Save as UTF-8 CSV.  
4. Run:

```bash
python3 scripts/analyze_reach.py -i path/to/my_posts.csv -o ./out --account yourhandle
```

### Minimum useful columns
- `text` (required)  
- `impressions` or `views` (required for ranking)  
- `created_at` (for hour/weekday)  
- Optional: `likes`, `replies`, `reposts`, `bookmarks`, `format`, `hashtags`, `topic_hint`

### Building a sheet by hand
If exports are limited, log each post for 2–4 weeks:
`date | text | impressions | likes | replies | reposts | media y/n | thread y/n`

Then add a `format` column (`single` / `thread` / `with_media` / `reply` / `quote`).

## Path B — API (advanced, optional)

Use **your** developer app with **read** scopes only for your user timeline + public metrics.

- Do **not** store API keys inside this pack folder if you might zip/share it.  
- Put secrets in environment variables or a gitignored `.env` outside the pack.  
- This release does **not** ship a live OAuth client — by design (portability + safety).  
- You may write a thin adapter that outputs the same CSV schema, then call `analyze_reach.py`.

## Path C — Agent paste
Paste up to ~100 posts as JSON/CSV into your agent and ask it to normalize to schema, write a temp CSV, and run the script in the sandbox.

## Validation
After import, impressions should be > 0 for most rows. If everything is 0, ranking is meaningless — fix the metrics column mapping.
