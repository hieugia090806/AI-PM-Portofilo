# Day 21: Text Data 🔤

> **Phase 3: Applied pandas** · ⏱️ 45 minutes

## What you will learn

The `.str` accessor applies Python's string methods (and regex!) to a whole column at once. You will analyse review comments, email domains and JSON event data, which is also the first step of every NLP project (tokenising, counting words, extracting patterns).

## Concepts

| Concept | Example |
|---------|---------|
| Vectorised string methods | `s.str.lower()`, `.str.strip()`, `.str.len()`, `.str[0]` |
| Split | `s.str.split("@").str[1]`; `expand=True` gives columns |
| Search | `s.str.contains("delivery", case=False, na=False)` |
| Regex replace | `s.str.replace(r"^(.)[^@]*(@.*)$", r"\1***\2", regex=True)` |
| Extract | `s.str.extract(r"(\d+)")` (first match), `.str.extractall(...)` (every match) |
| Lists to rows | `s.str.split().explode()` |
| JSON column | `pd.json_normalize(s.map(json.loads).tolist())` |

`na=False` matters: `str.contains` returns NaN for missing text, and NaN in a boolean mask raises an error.

## Your tasks (in `text_data.py`)

1. `email_domains` 2. `extract_unit_codes` 3. `keyword_flags` 4. `top_words`
5. `parse_properties` (JSON to columns) 6. `mask_emails` (privacy!) 7. `name_initials`

## How to check your work

```bash
cd "Day21 - Text Data"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `extractall` returns a frame with a MultiIndex; column `0` holds the first capture group.
* After `pd.json_normalize`, set `props.index = events.index` before `pd.concat(axis=1)`.

</details>

## Stretch goals ⭐

1. Remove stop words (`"a"`, `"the"`, `"to"`...) before counting words.
2. Compare the average rating of reviews mentioning "delivery" with the others.

## Self-check questions

* Why is `.str.contains(...)` without `na=False` dangerous as a filter?
* What does `explode` do to the row count?
