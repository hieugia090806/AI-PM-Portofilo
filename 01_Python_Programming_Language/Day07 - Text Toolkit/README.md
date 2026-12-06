# Day 07: Text Toolkit 🔤

> **Phase 1: Foundations** · Level: Basic+ · Time: about 1.5 hours

## What you will build

A toolbox of string functions you will reuse many times: vowel counter, palindrome checker, acronym maker, Caesar cipher, email masker and URL slug generator.

```
>>> caesar("Hello, World!", 3)
'Khoor, Zruog!'
>>> mask_email("giahieu@gmail.com")
'g*****u@gmail.com'
>>> slugify("  Hello World! Python 101 ")
'hello-world-python-101'
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Strings are immutable sequences | `s[0]`, `s[-1]`, `len(s)`; you cannot do `s[0] = "x"` |
| Slicing | `s[1:4]`, `s[:3]`, `s[::-1]` (reverse!) |
| Common methods | `.lower()`, `.upper()`, `.strip()`, `.split()`, `.replace()`, `.startswith()` |
| Character tests | `.isalpha()`, `.isdigit()`, `.isalnum()`, `.isupper()` |
| `in` for substrings | `"@" in email` |
| `str.join` | `"-".join(["a", "b"])` gives `"a-b"` |
| `ord()` / `chr()` | `ord("a")` is 97, `chr(98)` is `"b"` |
| `str.partition` | `"a@b.com".partition("@")` gives `("a", "@", "b.com")` |

## Your tasks (in `text_toolkit.py`)

1. `count_vowels(text)`: count `a e i o u`, upper or lower case.
2. `is_palindrome(text)`: ignore case and any character that is not a letter or digit. `"A man, a plan, a canal: Panama"` is `True`.
3. `reverse_words(sentence)`: `"I love Python"` gives `"Python love I"` (single spaces in the result).
4. `acronym(phrase)`: first letter of each word, upper case. `"portable network graphics"` gives `"PNG"`. Hyphens split words too: `"Just-in-time"` gives `"JIT"`.
5. `caesar(text, shift)`: shift letters, keep the case, leave other characters alone, wrap around `z → a`. A negative shift decodes.
6. `mask_email(email)`: keep the first and last character of the part before `@` and replace the middle with `*`. If that part has 2 characters or fewer, replace all of it with `*`. Invalid email (no `@`) raises `ValueError`.
7. `slugify(title)`: lower case, keep letters and digits, turn every run of other characters into a single `-`, no `-` at the start or end.

## How to check your work

```bash
cd "Day07 - Text Toolkit"
python -m pytest -v
python text_toolkit.py
```

<details>
<summary>💡 Hints</summary>

* Caesar for lower case: `chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))`. The `% 26` handles both wrapping and negative shifts.
* `slugify`: loop over characters; if `ch.isalnum()` add it, otherwise add a `-` only when the last added character is not already `-`. Finally `.strip("-")`.
* `acronym`: replace `-` with a space first, then `.split()`.

</details>

## Stretch goals ⭐

1. `vigenere(text, key)`: a Caesar cipher with a different shift per letter.
2. Make `slugify` handle Vietnamese: `"Học Python"` should become `"hoc-python"` (look at `unicodedata.normalize("NFD", ...)`; watch out for `đ`).
3. `word_wrap(text, width)`: split a long paragraph into lines of at most `width` characters.

## Self-check questions

* Why does `s.upper()` not change `s` itself?
* What does `"abc"[::-1]` return, and why?
* What is the difference between `s.split()` and `s.split(" ")` for `"a  b"`?
