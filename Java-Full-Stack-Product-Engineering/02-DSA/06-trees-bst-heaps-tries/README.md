# Trees, Binary Search Trees, Heaps, Priority Queues & Tries

![Binary Tree Traversals](../../assets/dsa/binary-tree-traversals.svg)

![Min-Heap Array Mapping](../../assets/dsa/heap-array-mapping.svg)

---

## 1. Binary Trees & BST Essentials
- **Always distinguish:**
  - *Return height* vs. *update global answer* (e.g., **Diameter of Binary Tree**, **Binary Tree Maximum Path Sum**!).
  - *Validate BST:* **Never** check only `node.left.val < node.val < node.right.val`! Pass strict **`(long min, long max)`** bounds down recursively so deep grandchildren cannot violate ancestor invariants!
- **Lowest Common Ancestor (LCA):**
  - General binary tree: `O(n)` postorder — if both left & right return non-null, current node is LCA!
  - BST: `O(h)` iterative — walk left if both `< root`, right if both `> root`, else split point = LCA.

---

## 2. Heaps / `PriorityQueue` — Top-`K` Pattern (`O(n log k)`)
- **Rule of thumb:**
  - Want **K largest** elements? Use a **MIN-heap of size `k`** (evict the smallest whenever `size > k`!).
  - Want **K smallest** elements? Use a **MAX-heap of size `k`**.
- **Two-Heap Running Median:** `maxHeap` (lower half) + `minHeap` (upper half), keeping `0 <= maxHeap.size() - minHeap.size() <= 1` → `addNum` `O(log n)`, `findMedian` `O(1)`.
- **Edge case:** Beware `(a, b) -> b - a` overflow in comparator! Always use `Comparator.reverseOrder()` or `Integer.compare(b, a)`.

---

## 3. Trie (Prefix Tree) — Autocomplete & Word Dictionaries
```java
public class Trie {
    private static final class Node {
        final Node[] children = new Node[26];
        boolean isWord;
    }

    private final Node root = new Node();

    public void insert(String word) {
        Node curr = root;
        for (int i = 0; i < word.length(); i++) {
            int idx = word.charAt(i) - 'a';
            if (curr.children[idx] == null) curr.children[idx] = new Node();
            curr = curr.children[idx];
        }
        curr.isWord = true;
    }

    public boolean startsWith(String prefix) { return findNode(prefix) != null; }
    public boolean search(String word) {
        Node n = findNode(word);
        return n != null && n.isWord;
    }

    private Node findNode(String s) {
        Node curr = root;
        for (int i = 0; i < s.length(); i++) {
            curr = curr.children[s.charAt(i) - 'a'];
            if (curr == null) return null;
        }
        return curr;
    }
}
```
- **Complexity:** `O(L)` per insert/search/prefix (`L` = word length), independent of dictionary size `N`!
- **Production follow-up:** For Unicode/huge memory efficiency, use `Map<Character, Node>` or compressed **Radix Tree** + top-`k` cached prefixes per node (see HLD Search Autocomplete in Batch 10!).
