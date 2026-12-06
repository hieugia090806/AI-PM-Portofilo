# Day 20: Log File Analyzer 🔎

> **Phase 2: Intermediate** · Level: Intermediate+ · Time: about 2 hours

## What you will build

A tool that reads a web server log (`data/server.log`), turns every line into structured data, skips garbage lines, and answers real questions: how many errors? which hour was the worst? which client calls the most? which endpoint is the slowest? It combines **files, regex, datetime, dicts, Counter, sorting and exceptions** from the whole of Phase 2.

Each log line looks like this:

```
2026-12-06 13:00:00 [INFO] 10.0.0.5 GET /api/users 200 0.05
└──── timestamp ───┘ level  client ip  method path  status  seconds
```

```
Parsed 60 records (2 bad lines skipped)
Levels   : {'INFO': 35, 'WARNING': 17, 'ERROR': 8}
Statuses : {'2xx': 35, '4xx': 17, '5xx': 8}
Top IPs  : [('10.0.0.5', 24), ('10.0.0.7', 12), ('172.16.0.3', 12)]
Slowest  : [('/api/grades', 0.912), ('/health', 0.347), ('/api/login', 0.33)]
Errors/h : {'13:00': 3, '14:00': 4, '15:00': 1}
```

## Concepts you will practise

| Concept | Where |
|---------|-------|
| Named groups and `re.compile` | `LINE_RE`, `parse_line` |
| Type conversion of parsed text | `datetime.strptime`, `int`, `float` |
| Reading a file line by line | `parse_file` (never `read()` a huge log at once) |
| `collections.Counter` | Levels, IPs, status classes |
| Grouping and averaging | `slowest_endpoints` |
| Sorting with tie breakers | `key=lambda kv: (-kv[1], kv[0])` |
| Writing a report file | `write_report` |

## Your tasks (in `log_analyzer.py`)

1. `parse_line(line)`: return a dict with keys `timestamp` (`datetime`), `level`, `ip`, `method`, `path`, `status` (`int`), `duration` (`float`); return `None` for lines that do not match.
2. `parse_file(path)`: return `(records, bad_count)`; blank lines are ignored (not counted as bad).
3. `count_by_level(records)`: a `Counter`.
4. `status_classes(records)`: `{"2xx": n, "4xx": n, "5xx": n}`, only for classes that appear, keys sorted.
5. `errors_per_hour(records)`: count of `ERROR` records per hour as `{"13:00": n, ...}`, keys sorted.
6. `top_ips(records, n=3)`: `[(ip, count), ...]` most requests first, ties by IP text.
7. `slowest_endpoints(records, n=3)`: `[(path, average duration rounded to 3 decimals), ...]` slowest first.
8. `write_report(records, bad_count, path)`: write the summary shown above to a text file (exact format is up to you, the test only checks a few lines).

## How to check your work

```bash
cd "Day20 - Log File Analyzer"
python -m pytest -v
python log_analyzer.py
```

<details>
<summary>💡 Hints</summary>

* Pattern skeleton:
  `r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[(?P<level>[A-Z]+)\] (?P<ip>\S+) ..."`
* `f"{status // 100}xx"` turns `404` into `"4xx"`.
* For averages, collect `{path: [durations]}` first, then compute.

</details>

## Stretch goals ⭐

1. Accept a `--since 14:00` option and only analyse newer lines.
2. Detect "bursts": any IP with more than 5 requests within the same minute.
3. Make `parse_file` a **generator** that `yield`s records one by one (this is Day 23's topic; try it early!).
