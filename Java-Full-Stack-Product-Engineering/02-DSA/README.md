# Data Structures and Algorithms

## Learning Objectives

- Analyze time and space complexity.
- Recognize patterns instead of memorizing solutions.
- Implement robust Java solutions with edge cases.
- Explain brute force, optimization, dry run, and follow-ups.

## Learning Order

1. Complexity, arrays, strings
2. Hashing, linked lists, stacks, queues
3. Recursion, binary search, two pointers, sliding window
4. Trees, heaps, tries
5. Graphs and union-find
6. Greedy and dynamic programming
7. Backtracking and advanced graphs

## Standard Problem Template

For every problem:

1. Restate input, output, and constraints.
2. Provide brute-force approach.
3. Derive why optimization is needed.
4. State invariant or recurrence.
5. Implement Java.
6. Dry-run edge values.
7. State time and space complexity.
8. Discuss follow-up questions.

## Complexity

| Notation | Meaning |
|---|---|
| O(1) | Constant additional or execution work |
| O(log n) | Halves or partitions the search space |
| O(n) | Scans each element once |
| O(n log n) | Comparison sorting or divide and merge |
| O(n^2) | Nested element relationships |

Time and space are separate constraints. An optimized time solution may still consume additional memory.

## Core Patterns

| Pattern | Typical signals |
|---|---|
| Two pointers | Sorted array or shrinking interval |
| Sliding window | Contiguous subarray or substring |
| Hashing | Frequency, complement, seen key |
| Binary search | Sorted or monotonic predicate |
| Tree DFS | Preorder, inorder, postorder, subtree |
| Graph BFS | Minimum unweighted edges |
| Graph DFS | Reachability, components, cycle |
| DP | Optimal substructure and overlapping subproblems |
| Monotonic stack | Previous/next greater or smaller |

## Practice: Two Sum

Try the exercise-first version in the [Problem-Solving Workbook](../20-Coding-Practice/PROBLEM-SOLVING-WORKBOOK.md#exercise-a-pair-with-target-sum). It contains constraints, clarifying questions, and progressive hints. Keep your attempt independent before consulting the separate [worked solution](../20-Coding-Practice/SOLUTIONS.md#exercise-a-pair-with-target-sum).
