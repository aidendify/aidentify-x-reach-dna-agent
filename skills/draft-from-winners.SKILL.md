# Draft-from-Winners Skill

**Role**: Write new X posts grounded in the user’s top-quartile history  
**Inputs**: `top_posts.json` or top section of `dna-report.md` + voice notes from `config.example.yaml`  
**Output**: N drafts (default 5) each with metadata  

## Hard rules
1. **Read-only regarding X** — never post; output text only.  
2. Every draft MUST include `inspired_by: [post_ids or snippets]`.  
3. Match winning **format + length bucket** unless user asks to explore.  
4. Prefer user’s real topics and phrasing patterns over generic hustle-speak.  
5. Ban: “game-changer”, “unleash”, “delve”, “in today’s fast-paced world”.  

## Process
1. Cluster top posts by topic/format.  
2. Extract hooks (first line), structure (list/story/claim), CTA style.  
3. Draft N posts: remix, don’t plagiarize word-for-word.  
4. For each draft output:

```
### Draft k
- format:
- target_length_bucket:
- target_hour_hint:
- inspired_by:
- text:
- why_this_should_work: (1–2 lines tied to DNA)
```

5. Offer one “explore” draft that violates one variable on purpose (labeled).  

## Rubric
- Sounds like the user, not a brand intern  
- Concrete > vague  
- Human can post with ≤2 min edit  

## Failure
- No top posts provided → refuse and ask for analyzer output  
- User asks to scrape others’ private data → refuse  
