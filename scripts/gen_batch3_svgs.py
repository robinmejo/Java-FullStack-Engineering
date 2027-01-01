"""Generate Batch 3 DSA SVG diagrams (12 verified SVGs)."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from svg_builder import SvgCanvas

OUT = ROOT / "Java-Full-Stack-Product-Engineering" / "assets" / "dsa"


def gen_prefix_sum() -> None:
    c = SvgCanvas(980, 320, "Prefix Sum Array Pattern",
                  "Shows original array, cumulative prefix array, and O(1) range sum query formula prefix[r+1] - prefix[l].")
    c.header("Prefix Sum Pattern — O(1) Range Queries", "Precompute once in O(n); answer any subarray sum query [l..r] in O(1)", y=34)
    nums = [3, 1, 4, 2, 5, 1]
    pref = [0, 3, 4, 8, 10, 15, 16]
    c.text(58, 108, "nums[]:", size=12, weight="700", mono=True)
    for i, v in enumerate(nums):
        tone = "amber" if 1 <= i <= 4 else "slate"
        c.box(148 + i * 92, 82, 80, 44, str(v), [f"i={i}"], tone=tone, title_size=13, line_size=9.5, shadow=False)

    c.text(46, 198, "prefix[]:", size=12, weight="700", mono=True)
    for i, v in enumerate(pref):
        tone = "green" if i == 5 else ("red" if i == 1 else "blue")
        c.box(148 + i * 92, 172, 80, 44, str(v), [f"p[{i}]"], tone=tone, title_size=13, line_size=9.5, shadow=False)

    c.arrow(188 + 1 * 92, 216, 188 + 5 * 92, 216, label="sum(1..4) = p[5] - p[1] = 15 - 3 = 12", label_dy=24, color="#16A34A", marker="arrow-green", both=True)
    c.badge(180, 262, "With negatives? Use HashMap<prefixSum, count/firstIndex> (sliding window fails!)", tone="teal", w=620)
    c.footer("Difference Array is the inverse: add +v at diff[l] and -v at diff[r+1] for O(1) range updates.")
    c.save(OUT / "array-prefix-sum-diff.svg")


def gen_two_pointers() -> None:
    c = SvgCanvas(980, 310, "Two Pointers Pattern (Sorted Array)",
                  "Left and right pointers converging on a sorted array to find a target pair sum in O(n) time and O(1) space.")
    c.header("Two Pointers — Converging Search on Sorted Array", "Target sum = 13 · Move left++ if sum too small, right-- if sum too large", y=34)
    arr = [1, 3, 4, 6, 8, 10, 14]
    for i, v in enumerate(arr):
        tone = "green" if i in (1, 5) else "slate"
        c.box(120 + i * 106, 118, 86, 48, str(v), [f"idx {i}"], tone=tone, title_size=14, line_size=9.5, shadow=False)
    c.box(120 + 1 * 106, 62, 86, 30, "L →", [], tone="blue", title_size=11.5, shadow=False)
    c.box(120 + 5 * 106, 62, 86, 30, "← R", [], tone="red", title_size=11.5, shadow=False)
    c.arrow(163 + 1 * 106, 92, 163 + 1 * 106, 118, marker="arrow-blue")
    c.arrow(163 + 5 * 106, 92, 163 + 5 * 106, 118, marker="arrow-red")
    c.text(490, 212, "3 + 10 = 13 == target  ✓   (Previous: 1+14=15 > 13 ⇒ R--,  1+10=11 < 13 ⇒ L++)", size=12, color="#14532D", weight="700", anchor="middle")
    c.badge(210, 240, "Time: O(n) single pass · Space: O(1) · Sorted input eliminates O(n²) pairs", tone="blue", w=560)
    c.footer("Also covers Fast/Slow pointers (Floyd cycle detection) and Read/Write in-place deduplication.")
    c.save(OUT / "two-pointers-pattern.svg")


def gen_sliding_window() -> None:
    c = SvgCanvas(980, 320, "Sliding Window Pattern",
                  "Expand right pointer to include new element, shrink left pointer while invariant is violated.")
    c.header("Sliding Window — Dynamic Window Invariant", "Each element enters via right and exits via left at most ONCE → O(n) total", y=34)
    chars = list("abcbdeaf")
    for i, ch in enumerate(chars):
        tone = "teal" if 2 <= i <= 5 else "slate"
        c.box(110 + i * 96, 112, 78, 48, ch, [f"i={i}"], tone=tone, title_size=15, line_size=9.5, shadow=False)
    c.raw('<rect x="296" y="102" width="380" height="68" rx="10" fill="none" stroke="#0D9488" stroke-width="2.2" stroke-dasharray="6 4"/>')
    c.text(486, 88, "Active Window: \"cbde\" (no duplicates, len = 4)", size=12, color="#134E4A", weight="700", anchor="middle")
    c.arrow(302, 186, 378, 186, label="shrink L", label_dy=18, color="#DC2626", marker="arrow-red")
    c.arrow(594, 186, 670, 186, label="expand R", label_dy=18, color="#16A34A", marker="arrow-green")
    c.badge(180, 238, "Rule: Maintain monotonicity! (Negative numbers break shrink condition for sum targets)", tone="amber", w=620)
    c.footer("Fixed window size k: subtract nums[r - k] when adding nums[r]. Variable window: while (invalid) shrink left.")
    c.save(OUT / "sliding-window-pattern.svg")


def gen_binary_search() -> None:
    c = SvgCanvas(980, 320, "Binary Search on Answer Space",
                  "Monotonic boolean predicate F,F,F,T,T,T over feasible answer range allowing O(log(max-min)) search for the first True.")
    c.header("Binary Search on Answer Space — First True Pattern", "Find minimum feasible capacity where canShip(mid) becomes true (monotonic F…F T…T)", y=34)
    vals = [("8", "F", "red"), ("9", "F", "red"), ("10", "F", "red"), ("11", "T", "green"), ("12", "T", "green"), ("13", "T", "green"), ("14", "T", "green")]
    for i, (v, flag, tone) in enumerate(vals):
        c.box(116 + i * 108, 118, 86, 54, f"cap={v}", [f"ok={flag}"], tone=tone, title_size=12, line_size=10.5, shadow=False)
    c.text(490, 92, "Monotonic predicate boundary: answer = first TRUE (cap = 11)", size=12, color="#14532D", weight="700", anchor="middle")
    c.text(280, 212, "canShip(mid) == false → lo = mid + 1", size=11.5, color="#7F1D1D", weight="600", anchor="middle")
    c.text(700, 212, "canShip(mid) == true → hi = mid (keep candidate!)", size=11.5, color="#14532D", weight="600", anchor="middle")
    c.badge(185, 240, "Overflow-safe mid:  int mid = lo + (hi - lo) / 2;  (never (lo + hi) / 2!)", tone="blue", w=610)
    c.footer("Loop condition: while (lo < hi) converges cleanly to lo == hi for first-true/lower-bound templates.")
    c.save(OUT / "binary-search-space.svg")


def gen_linked_list_reversal() -> None:
    c = SvgCanvas(980, 320, "Iterative Linked List Reversal",
                  "Three-pointer swap showing prev, curr, and nextNode during in-place linked list reversal in O(n) time and O(1) space.")
    c.header("In-Place Linked List Reversal — 3-Pointer Step", "Save next BEFORE flipping curr.next = prev so the tail is never lost", y=34)

    c.panel(36, 78, 908, 180, "Mid-Execution Snapshot", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(74, 136, 98, 44, "null", [], tone="slate", shadow=False)
    c.box(232, 136, 98, 44, "1", ["prev"], tone="green", shadow=False)
    c.box(410, 136, 98, 44, "2", ["curr"], tone="amber", shadow=False)
    c.box(588, 136, 98, 44, "3", ["next"], tone="blue", shadow=False)
    c.box(766, 136, 98, 44, "4 → null", [], tone="slate", shadow=False)

    c.arrow(232, 158, 172, 158, color="#16A34A", marker="arrow-green")
    c.arrow(410, 158, 330, 158, label="curr.next=prev", label_dy=-14, color="#DC2626", marker="arrow-red")
    c.arrow(686, 158, 766, 158, color="#2563EB", marker="arrow-blue")

    c.text(490, 224, "1) next = curr.next;   2) curr.next = prev;   3) prev = curr;   4) curr = next;", size=12, color="#0F172A", weight="700", anchor="middle", mono=True)
    c.footer("Time: O(n) · Space: O(1) iterative (beats O(n) call-stack space of recursive reversal for huge lists).")
    c.save(OUT / "linked-list-reversal.svg")


def gen_monotonic_stack() -> None:
    c = SvgCanvas(980, 340, "Monotonic Decreasing Stack (Daily Temperatures)",
                  "Shows temperatures array and stack storing unresolved indices in decreasing order; when a warmer day arrives, pop and compute index delta.")
    c.header("Monotonic Decreasing Stack — Next Greater Element", "Store indices in decreasing temp order; pop immediately when a warmer day arrives", y=34)
    temps = [73, 74, 75, 71, 69, 72]
    ans = [1, 1, 0, 2, 1, 0]
    for i, t in enumerate(temps):
        tone = "green" if i == 5 else ("amber" if i in (2, 3, 4) else "slate")
        c.box(64 + i * 96, 96, 80, 48, f"{t}°", [f"i={i}"], tone=tone, title_size=13, line_size=9.5, shadow=False)
        c.text(104 + i * 96, 168, f"ans={ans[i]}", size=10.5, color="#475569", anchor="middle", mono=True)

    c.panel(666, 78, 276, 180, "At i=5 (temp = 72°)", fill="#FFFBEB", stroke="#D97706")
    c.box(694, 114, 220, 34, "pop i=4 (69°) → ans[4]=5-4=1", [], tone="green", title_size=10, shadow=False)
    c.box(694, 158, 220, 34, "pop i=3 (71°) → ans[3]=5-3=2", [], tone="green", title_size=10, shadow=False)
    c.box(694, 202, 220, 34, "stop at i=2 (75° >= 72°); push 5", [], tone="blue", title_size=10, shadow=False)

    c.badge(130, 232, "Amortized O(n): every index is pushed once and popped at most once!", tone="blue", w=490)
    c.footer("Use ArrayDeque<Integer> in Java (never legacy synchronized Stack). Monotonic Queue solves Sliding Window Maximum.")
    c.save(OUT / "monotonic-stack-pattern.svg")


def gen_tree_traversals() -> None:
    c = SvgCanvas(980, 370, "Binary Tree Traversal Orders",
                  "Sample binary tree showing preorder, inorder, postorder, and level-order BFS output sequences.")
    c.header("Binary Tree Traversals — DFS vs. BFS Orders", "Inorder traversal of a valid BST always yields strictly sorted ascending values", y=34)

    # Edges first
    edges = [((280, 118), (170, 186)), ((280, 118), (390, 186)), ((170, 186), (110, 260)), ((170, 186), (230, 260)), ((390, 186), (450, 260))]
    for (x1, y1), (x2, y2) in edges:
        c.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#475569" stroke-width="2"/>')

    nodes = [(280, 118, "4", "blue"), (170, 186, "2", "teal"), (390, 186, "6", "teal"), (110, 260, "1", "green"), (230, 260, "3", "green"), (450, 260, "7", "green")]
    for nx, ny, lbl, tone in nodes:
        fill = {"blue": "#DBEAFE", "teal": "#CCFBF1", "green": "#DCFCE7"}[tone]
        stroke = {"blue": "#2563EB", "teal": "#0D9488", "green": "#16A34A"}[tone]
        c.raw(f'<circle cx="{nx}" cy="{ny}" r="24" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        c.text(nx, ny + 5, lbl, size=14, weight="700", anchor="middle")

    c.panel(548, 86, 396, 224, "Output Sequences", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(572, 118, 348, 38, "Preorder (Root-L-R):   4, 2, 1, 3, 6, 7", [], tone="blue", title_size=11, shadow=False)
    c.box(572, 166, 348, 38, "Inorder (L-Root-R):    1, 2, 3, 4, 6, 7", [], tone="green", title_size=11, shadow=False)
    c.box(572, 214, 348, 38, "Postorder (L-R-Root):  1, 3, 2, 7, 6, 4", [], tone="amber", title_size=11, shadow=False)
    c.box(572, 262, 348, 38, "Level-Order (BFS Q):   4, 2, 6, 1, 3, 7", [], tone="purple", title_size=11, shadow=False)

    c.footer("Time: O(n) for all traversals · Space: O(h) DFS stack (O(log n) balanced, O(n) skewed) · O(w) BFS queue.")
    c.save(OUT / "binary-tree-traversals.svg")


def gen_heap_array() -> None:
    c = SvgCanvas(980, 360, "Min-Heap Binary Tree to Array Mapping",
                  "Illustrates complete binary min-heap mapped onto a 0-indexed array using parent=(i-1)/2, left=2i+1, right=2i+2.")
    c.header("Min-Heap (PriorityQueue) — Complete Tree in an Array", "Zero node pointers needed · Index math gives parent & children in O(1)", y=34)

    edges = [((240, 108), (150, 174)), ((240, 108), (330, 174)), ((150, 174), (96, 240)), ((150, 174), (204, 240)), ((330, 174), (276, 240))]
    for (x1, y1), (x2, y2) in edges:
        c.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#475569" stroke-width="2"/>')
    for nx, ny, lbl in [(240, 108, "2"), (150, 174, "5"), (330, 174, "4"), (96, 240, "9"), (204, 240, "8"), (276, 240, "7")]:
        c.raw(f'<circle cx="{nx}" cy="{ny}" r="22" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>')
        c.text(nx, ny + 5, lbl, size=13, weight="700", anchor="middle")

    c.panel(440, 88, 504, 186, "Backing 0-Indexed Array", fill="#F8FAFC", stroke="#CBD5E1")
    arr = [2, 5, 4, 9, 8, 7]
    for i, v in enumerate(arr):
        c.box(464 + i * 76, 128, 66, 48, str(v), [f"i={i}"], tone="amber" if i == 0 else "blue", title_size=13, line_size=9.5, shadow=False)
    c.text(692, 212, "parent(i) = (i - 1) / 2    left(i) = 2i + 1    right(i) = 2i + 2", size=11, color="#0F172A", weight="700", anchor="middle", mono=True)
    c.text(692, 242, "peek() O(1) · offer()/poll() O(log n) · arbitrary remove(obj) O(n)", size=11, color="#475569", anchor="middle")
    c.footer("Java PriorityQueue is a MIN-heap by default. Max-heap: new PriorityQueue<>(Comparator.reverseOrder()).")
    c.save(OUT / "heap-array-mapping.svg")


def gen_graph_dijkstra() -> None:
    c = SvgCanvas(1000, 350, "Graph Traversal and Dijkstra Shortest Path",
                  "Comparison panel of BFS (unweighted shortest path), DFS (cycle/topo/explore), and Dijkstra (weighted non-negative shortest path).")
    c.header("Core Graph Algorithms — When to Pick Each", "Choose algorithm strictly by edge weights, direction, and goal", y=34)

    c.box(36, 86, 290, 196, "BFS (Queue)", ["Unweighted shortest path", "Level-by-level expansion", "Time: O(V + E)", "Example: min hops / word ladder"], tone="blue")
    c.box(355, 86, 290, 196, "DFS (Recursion / Stack)", ["Explore paths, components", "Cycle detect, Topo sort (DAG)", "Time: O(V + E)", "Example: course schedule, islands"], tone="green")
    c.box(674, 86, 290, 196, "Dijkstra (Min-Heap)", ["Weighted, NON-NEGATIVE edges", "Relax dist[v] > dist[u] + w", "Time: O((V + E) log V)", "Negative edges? Use Bellman-Ford!"], tone="amber")

    c.badge(180, 298, "Always track visited[] / dist[] BEFORE pushing duplicates to avoid exponential blowup", tone="red", w=640)
    c.footer("Kahn's Algorithm (in-degree == 0 queue) detects cycles in DAGs cleanly without recursion overflow risk.")
    c.save(OUT / "graph-bfs-dfs-dijkstra.svg")


def gen_dsu() -> None:
    c = SvgCanvas(980, 320, "Disjoint Set Union Path Compression",
                  "Before and after path compression showing a deep chain flattened directly to the root representative.")
    c.header("Disjoint Set Union (Union-Find) — Path Compression + Union by Rank", "Flattens trees on find(x) → amortized O(α(n)) ≈ O(1) per operation", y=34)

    c.panel(44, 78, 390, 186, "Before find(4)", fill="#FEF2F2", stroke="#DC2626")
    for idx, x in enumerate([90, 178, 266, 354]):
        c.raw(f'<circle cx="{x}" cy="170" r="22" fill="#FEE2E2" stroke="#DC2626" stroke-width="2"/>')
        c.text(x, 175, str(idx + 1), size=13, weight="700", anchor="middle")
        if idx > 0:
            c.arrow(x - 22, 170, x - 66, 170, marker="arrow-red")
    c.text(239, 232, "root = 1 (chain depth = 3)", size=11, color="#7F1D1D", anchor="middle", weight="600")

    c.arrow(446, 170, 530, 170, label="find(4)", color="#16A34A", marker="arrow-green", stroke_width=2.2)

    c.panel(544, 78, 390, 186, "After find(4) (Compressed)", fill="#F0FDF4", stroke="#16A34A")
    c.raw('<circle cx="739" cy="126" r="22" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>')
    c.text(739, 131, "1", size=13, weight="700", anchor="middle")
    for cx, lbl in [(624, "2"), (739, "3"), (854, "4")]:
        c.raw(f'<circle cx="{cx}" cy="212" r="22" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>')
        c.text(cx, 217, lbl, size=13, weight="700", anchor="middle")
        c.arrow(cx, 190, 739, 148, marker="arrow-green")

    c.footer("Used in Kruskal's Minimum Spanning Tree, dynamic network connectivity, and duplicate account merging.")
    c.save(OUT / "dsu-path-compression.svg")


def gen_backtracking_tree() -> None:
    c = SvgCanvas(980, 340, "Backtracking Decision Tree (Subsets of [1,2])",
                  "Binary choose/skip decision tree showing recursive exploration and undo step generating all subsets.")
    c.header("Backtracking Template — Choose · Explore · Unchoose", "Subsets of [1, 2]: branch on Include vs. Exclude at each index", y=34)
    edges = [((490, 100), (290, 176), "skip 1"), ((490, 100), (690, 176), "take 1"),
             ((290, 176), (190, 256), "skip 2"), ((290, 176), (390, 256), "take 2"),
             ((690, 176), (590, 256), "skip 2"), ((690, 176), (790, 256), "take 2")]
    for (x1, y1), (x2, y2), lbl in edges:
        c.arrow(x1, y1, x2, y2, label=lbl, label_dy=-8)

    c.box(445, 74, 90, 34, "[]", [], tone="slate", shadow=False)
    c.box(245, 158, 90, 34, "[]", [], tone="blue", shadow=False)
    c.box(645, 158, 90, 34, "[1]", [], tone="blue", shadow=False)
    c.box(145, 252, 90, 36, "[]", [], tone="green", shadow=False)
    c.box(345, 252, 90, 36, "[2]", [], tone="green", shadow=False)
    c.box(545, 252, 90, 36, "[1]", [], tone="green", shadow=False)
    c.box(745, 252, 90, 36, "[1, 2]", [], tone="green", shadow=False)

    c.footer("Critical rule: Copy path when recording a result (`new ArrayList<>(path)`), and ALWAYS undo (`path.removeLast()` / `remove(size-1)`) after recurse.")
    c.save(OUT / "recursion-backtracking-tree.svg")


def gen_dp_table() -> None:
    c = SvgCanvas(980, 330, "Dynamic Programming State Transition (0/1 Knapsack / LCS)",
                  "2D DP grid illustrating how cell dp[i][j] depends on already-computed neighbors above, left, and diagonal.")
    c.header("Dynamic Programming — Bottom-Up Dependency Order", "Identify (1) state, (2) recurrence, (3) base case, and (4) iteration order", y=34)

    c.panel(120, 78, 360, 198, "Cell Dependencies (e.g., LCS)", fill="#F8FAFC", stroke="#CBD5E1")
    for r in range(3):
        for col in range(4):
            cx, cy = 152 + col * 76, 114 + r * 48
            if (r, col) == (2, 3):
                tone, lbl = "green", "dp[i][j]"
            elif (r, col) == (1, 2):
                tone, lbl = "amber", "i-1,j-1"
            elif (r, col) in ((1, 3), (2, 2)):
                tone, lbl = "blue", "neighbor"
            else:
                tone, lbl = "slate", "done"
            c.box(cx, cy, 68, 40, lbl, [], tone=tone, title_size=9.5, rx=5, shadow=False)
    c.arrow(296, 190, 376, 220, color="#D97706", marker="arrow-amber")
    c.arrow(414, 202, 414, 210, color="#2563EB", marker="arrow-blue")

    c.panel(520, 78, 380, 198, "Evolution Ladder", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(544, 108, 332, 34, "1. Pure Recursion (exponential, prove recurrence)", [], tone="red", title_size=10.5, shadow=False)
    c.box(544, 152, 332, 34, "2. Top-Down Memoization (cache subproblems)", [], tone="amber", title_size=10.5, shadow=False)
    c.box(544, 196, 332, 34, "3. Bottom-Up Tabulation (iterative, no stack risk)", [], tone="blue", title_size=10.5, shadow=False)
    c.box(544, 236, 332, 30, "4. Space-Optimized Rolling Row (O(m) space!)", [], tone="green", title_size=10.5, shadow=False)

    c.footer("Always check whether dp[i] only depends on dp[i-1] — that collapses 2D O(n*m) memory to 1D O(m).")
    c.save(OUT / "dp-state-transition-table.svg")


if __name__ == "__main__":
    for fn in [
        gen_prefix_sum, gen_two_pointers, gen_sliding_window, gen_binary_search,
        gen_linked_list_reversal, gen_monotonic_stack, gen_tree_traversals, gen_heap_array,
        gen_graph_dijkstra, gen_dsu, gen_backtracking_tree, gen_dp_table,
    ]:
        fn()
    print(f"Generated 12 DSA SVGs in {OUT}")
