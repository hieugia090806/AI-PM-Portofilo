# Day 06: Pattern Printer 🔺

> **Phase 1: Foundations** · Level: Basic · Time: about 1.5 hours

## What you will build

A collection of loop exercises that produce text art and number sequences: FizzBuzz, triangles, pyramids, a multiplication table and a prime number finder. This is the day you get really comfortable with `for`, `range()` and **nested loops**.

```
>>> print(pyramid(4))
   *
  ***
 *****
*******

>>> print(multiplication_table(3))
   1   2   3
   2   4   6
   3   6   9
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `range(start, stop, step)` | `range(10, 0, -2)` gives 10, 8, 6, 4, 2 |
| Nested loops | A loop for rows, an inner loop for columns |
| Building a list in a loop | `rows = []` then `rows.append(...)` |
| Joining lines | `"\n".join(rows)` |
| String repetition | `" " * 3 + "*" * 5` |
| Modulo for divisibility | `n % 3 == 0` |
| Early `return` | Stop as soon as you know the answer (prime checking) |
| Digits with a `while` loop | `n % 10` is the last digit, `n // 10` removes it |

## Your tasks (in `patterns.py`)

1. `fizzbuzz(n)` returns a list of strings for 1..n: `"Fizz"` for multiples of 3, `"Buzz"` for 5, `"FizzBuzz"` for both, otherwise the number as text.
2. `triangle(n)` returns rows `*`, `**`, ... up to `n` stars, joined with newlines. `n = 0` gives `""`.
3. `pyramid(n)` returns a centred pyramid like the example (no trailing spaces).
4. `multiplication_table(n)` returns an `n × n` table; every number is right aligned in a width of 4 (`f"{x:4d}"`).
5. `is_prime(n)` returns `True` for primes. Numbers below 2 are not prime. Only test divisors up to `√n` (`i * i <= n`).
6. `primes_up_to(n)` returns a list of all primes `≤ n`.
7. `sum_of_digits(n)` returns the sum of the digits of a non-negative int using a `while` loop (no `str()`!).

## How to check your work

```bash
cd "Day06 - Pattern Printer"
python -m pytest -v
python patterns.py
```

<details>
<summary>💡 Hints</summary>

* Pyramid row `i` (1 based) has `n - i` spaces and `2 * i - 1` stars.
* Multiplication table: outer loop over rows `i`, inner loop over columns `j`, build each row as a string with `+=`, then append it.
* Why only up to √n? If `n = a * b` and both `a` and `b` are bigger than √n, then `a * b > n`. Contradiction!

</details>

## Stretch goals ⭐

1. `diamond(n)`: a pyramid followed by an upside down pyramid.
2. Implement the **Sieve of Eratosthenes** for `primes_up_to` and compare speed for `n = 100_000` using `time.perf_counter()`.
3. Print Pascal's triangle.

## Self-check questions

* How many times does the inner loop run in total for an `n × n` table?
* Why is checking divisors up to `√n` so much faster than up to `n`?
* What does `range(5, 0, -1)` produce?
