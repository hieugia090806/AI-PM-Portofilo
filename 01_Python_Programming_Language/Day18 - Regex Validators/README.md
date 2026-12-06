# Day 18: Regex Validators 🔐

> **Phase 2: Intermediate** · Level: Intermediate+ · Time: about 2 hours

## What you will build

A validation toolkit for a student app: check password strength, validate emails and Vietnamese phone numbers, parse Swinburne student emails, pull unit codes and hashtags out of text, hide phone numbers, and generate secure passwords.

```python
>>> password_strength("hieu2006")
(3, 'medium')
>>> is_valid_vn_phone("+84 912 345 678")
True
>>> parse_student_email("105565520@student.swin.edu.au")
{'student_id': '105565520', 'domain': 'student.swin.edu.au'}
>>> extract_unit_codes("Enrolled in COS30082, INF10025 and cos40005")
['COS30082', 'INF10025']
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Raw strings | `r"\d+"` so backslashes are not escapes |
| Character classes | `\d` digit, `\w` word char, `\s` space, `[A-Z]`, `[^@]` |
| Quantifiers | `+` one or more, `*` zero or more, `?` optional, `{5}` exactly 5, `{2,4}` |
| Anchors | `^` start, `$` end, `\b` word boundary |
| `re.fullmatch` vs `re.search` vs `re.findall` | Whole string, anywhere, all matches |
| Groups and named groups | `(?P<id>\d+)` then `m.group("id")` or `m.groupdict()` |
| `re.sub` | Replace matches: `re.sub(r"\d", "#", text)` |
| `re.compile` and flags | `re.compile(r"...", re.IGNORECASE)` |
| `secrets` vs `random` | Use `secrets` for anything security related |

## Your tasks (in `validators.py`)

1. `password_strength(password)`: one point each for length ≥ 8, a lower case letter, an upper case letter, a digit, a symbol (anything that is not a letter or digit). Return `(score, label)` where label is `"weak"` (0 to 2), `"medium"` (3 to 4) or `"strong"` (5).
2. `is_valid_email(email)`: something like `name@domain.tld`: no spaces, exactly one `@`, a dot in the domain, and a TLD of at least 2 letters.
3. `is_valid_vn_phone(phone)`: ignore spaces, dots and dashes first. Valid: starts with `0` or `+84`, then one of `3 5 7 8 9`, then exactly 8 digits.
4. `parse_student_email(email)`: for `<digits>@student.swin.edu.au` return `{"student_id": ..., "domain": ...}` using **named groups**; otherwise `None`.
5. `extract_unit_codes(text)`: all codes of 3 **upper case** letters plus 5 digits, as whole words, without duplicates, in order of first appearance.
6. `extract_hashtags(text)`: hashtags like `#Python` or `#ai_2026`, returned lower case, without `#`, no duplicates, in order.
7. `redact_phones(text)`: replace every Vietnamese phone number written as 10 digits starting with `0` (for example `0912345678`) with `[PHONE]`.
8. `generate_password(length=12)`: use `secrets`; must contain at least one lower case letter, one upper case letter, one digit and one symbol from `SYMBOLS`; `length < 8` raises `ValueError`.

## How to check your work

```bash
cd "Day18 - Regex Validators"
python -m pytest -v
python validators.py
```

<details>
<summary>💡 Hints</summary>

* Test your patterns live on [regex101.com](https://regex101.com) (choose the Python flavour).
* Phone: `re.sub(r"[\s.\-]", "", phone)` first, then `re.fullmatch(r"(0|\+84)[35789]\d{8}", cleaned)`.
* Unit codes: `\b[A-Z]{3}\d{5}\b`. Unique in order: `list(dict.fromkeys(items))`.
* A simple way to guarantee each class in a password: pick one from each class, fill the rest from all characters, then shuffle with `secrets.SystemRandom().shuffle(chars)`.

</details>

## Stretch goals ⭐

1. Explain **why** each password failed (return the missing rules as a list).
2. Validate Vietnamese citizen ID numbers (12 digits) and format them as `0xx xxx xxx xxx`.
3. Parse dates written as `dd/mm/yyyy` with named groups and turn them into `datetime.date` (Day 19 preview).

## Self-check questions

* What is the difference between `re.match`, `re.search` and `re.fullmatch`?
* Why is `.*` called "greedy", and what does `.*?` do?
* Why should you never use the `random` module to generate passwords?
