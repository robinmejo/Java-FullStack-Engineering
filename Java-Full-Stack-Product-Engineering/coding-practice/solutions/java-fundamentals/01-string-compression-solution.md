# Solution JF-01: Run-Length String Compression

- **Difficulty:** Beginner → Intermediate
- **Problem:** [01-string-compression-and-pool.md](../../java-fundamentals/01-string-compression-and-pool.md)
- **Executable Java 21 Code:** [StringCompressionSolution.java](StringCompressionSolution.java) *(compiled & tested with JDK 21)*

## Approaches Compared
| Approach | Time | Extra Space | Bottleneck / Note |
|---|---|---|---|
| Brute force (`result += ...`) | `O(n²)` | `O(n²)` transient garbage | Copies entire string on every append due to immutability |
| Single-pass `StringBuilder` | `O(n)` | `O(n)` | Always allocates buffer even if result isn't shorter |
| **Two-pass pre-sized `StringBuilder`** | **`O(n)`** | **`O(1)` if not shorter, else `O(n)`** | Zero wasted buffer allocation + exact capacity |

## Dry Run (`s = "aabcccccaaa"`, len = 11)
| Run Start `i` | Char | Run Length | Output Segment | Running `len` |
|---:|---|---:|---|---:|
| 0 | `'a'` | 2 | `"a2"` | 2 |
| 2 | `'b'` | 1 | `"b1"` | 4 |
| 3 | `'c'` | 5 | `"c5"` | 6 |
| 8 | `'a'` | 3 | `"a3"` | 8 (`< 11` → build!) |

- **Result:** `"a2b1c5a3"`.

## Edge Cases & Common Mistakes
- `""` or length 1–2 (`"aa"` → `"a2"` is **equal**, not *strictly* shorter → return `"aa"`).
- Multi-digit run lengths (`"aaaaaaaaaaaa"` → `"a12"`, contributes `1 + 2 = 3`, NOT `2`!).
- **Common mistake:** Forgetting to flush the final run when writing single-pointer `i` vs `i - 1` loops. Using the nested `while` inside `while (i < n)` avoids that bug completely!
- **Follow-up:** How would you handle inputs containing literal digits (e.g., `"a11b"`)? Escape digits or switch to a length-prefixed/binary RLE format.
- **Real-world use:** RLE ideas appear in columnar database compression (Parquet/ClickHouse), bitmap encoding, and HTTP/network frame compression.
