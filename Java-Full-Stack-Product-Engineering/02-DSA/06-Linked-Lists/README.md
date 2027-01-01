# Linked Lists

## Structure

A singly linked list node stores a value and a reference to its next node. Accessing the kth node requires traversal, so indexed lookup is O(n).

## Reversal

Maintain `previous`, `current`, and `next`. Before rewiring `current.next`, save the next reference. Advance until current is null. Time O(n), auxiliary space O(1).

```java
static final class Node {
    final int value;
    Node next;
    Node(int value, Node next) {
        this.value = value;
        this.next = next;
    }
}

static Node reverse(Node head) {
    Node previous = null;
    Node current = head;
    while (current != null) {
        Node next = current.next;
        current.next = previous;
        previous = current;
        current = next;
    }
    return previous;
}
```

Dry run for `1 -> 2 -> 3`: initially `previous=null`, `current=1`; save `2`, point `1.next` to null; then save `3`, point `2.next` to 1; finally point `3.next` to 2. Return node 3. Saving `next` before rewiring prevents losing the remaining list.

## Fast and Slow Pointers

Advance one pointer by one node and another by two. If a cycle exists, they eventually meet. For finding the middle, the slow pointer ends at the middle (for even length, convention depends on initialization).

## Dummy Head

A dummy node simplifies operations that may change the list head, such as deleting matching nodes or merging lists.

## Exercises

1. Reverse a list iteratively and recursively.
2. Find the middle node.
3. Merge two sorted lists.
4. Remove the nth node from the end.
5. Detect and locate a cycle.
