# Linked Lists

![In-Place Linked List Reversal](../../assets/dsa/linked-list-reversal.svg)

---

## Core Techniques (Eliminating Pointer Bugs)
1. **Dummy head node:** Eliminates special cases when deleting/inserting at `head`.
2. **Fast & Slow pointers (Floyd's Tortoise & Hare):** Middle node (`fast` moves 2×, `slow` moves 1×), cycle detection (`fast == slow`), and **cycle entry** (reset `slow = head`, advance both 1 step until they meet!).
3. **3-pointer iterative reversal:** Save `next = curr.next`, flip `curr.next = prev`, advance `prev = curr`, `curr = next`.

## Pattern: Reverse Linked List & Detect Cycle (Java)
```java
public class LinkedListPatterns {
    public static class ListNode {
        public int val;
        public ListNode next;
        public ListNode(int val) { this.val = val; }
    }

    // Iterative reversal: O(n) time, O(1) space
    public static ListNode reverse(ListNode head) {
        ListNode prev = null, curr = head;
        while (curr != null) {
            ListNode next = curr.next;
            curr.next = prev;
            prev = curr;
            curr = next;
        }
        return prev;
    }

    // Floyd cycle detection + entry node: O(n) time, O(1) space
    public static ListNode detectCycleStart(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) {
                ListNode p = head;
                while (p != slow) {
                    p = p.next;
                    slow = slow.next;
                }
                return p;
            }
        }
        return null;
    }
}
```

## Brute Force vs. Optimized Contrast
- **Cycle detection brute force:** `HashSet<ListNode>` (`O(n)` time, `O(n)` space).
- **Floyd's optimized:** `O(n)` time, **`O(1)` space** (check identity, never node values!).

## Edge Cases & Variations
- Empty list (`null`), single node, 2-node cycle, self-loop (`head.next = head`), deleting `n`-th node from end (dummy + gap of `n`!).
- **High-frequency variations:** Merge Two Sorted Lists, Merge `K` Sorted Lists (min-heap `O(N log K)`), Reverse Nodes in `k`-Group, Copy List with Random Pointer (`O(1)` interleave or `HashMap`), Reorder List (`find middle → reverse second half → weave`).
