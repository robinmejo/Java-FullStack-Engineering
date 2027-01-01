# Problem JF-01: Run-Length String Compression (Avoiding `O(n²)` String Copies)

- **Difficulty:** Beginner → Intermediate
- **Concepts Tested:** Strings, immutability, `StringBuilder`, edge cases, space/time trade-offs
- **Prerequisite:** [Strings, Pool & Builders](../../01-Core-Java/01-fundamentals/03-strings-pool-and-builders.md)

## Problem Statement
Given a string `s`, compress consecutive repeated characters into `<char><count>`. Return the **original string** if the compressed string is **not strictly shorter** than `s`.

## Input & Output
- **Input:** `String s`
- **Output:** `String` (compressed form if strictly shorter, otherwise `s`)

## Constraints
- `0 <= s.length() <= 100_000`
- Characters may be uppercase, lowercase, digits, or symbols (be careful if digits appear!).

## Examples
| Input | Output | Explanation |
|---|---|---|
| `"aabcccccaaa"` | `"a2b1c5a3"` | Length 8 < 11 |
| `"abcd"` | `"abcd"` | `"a1b1c1d1"` (len 8) is not shorter than 4 |
| `""` | `""` | Empty stays empty |
| `"aa"` | `"aa"` | `"a2"` (len 2) is not *strictly* shorter |

## Clarifying Questions to Ask Before Coding
1. Is comparison case-sensitive (`'A' != 'a'`)?
2. Should `null` return `null` or throw `IllegalArgumentException`?
3. If input contains digits, is ambiguity acceptable or is this strictly letters?
4. Can we count the final length *first* to avoid allocating a `StringBuilder` unnecessarily?

## Progressive Hints (Stop After Each Hint and Try Again!)
- **Hint 1:** Using `result += ch` inside a loop is `O(n²)` because `String` is immutable. What mutable class gives amortized `O(1)` append?
- **Hint 2:** Walk the string with a single index `i` and count the consecutive run length cleanly.
- **Hint 3:** You can return early if `compressedLength >= s.length()` without building the compressed string at all!

---
> When finished attempting independently, compare with: [Solution JF-01](../solutions/java-fundamentals/01-string-compression-solution.md)
