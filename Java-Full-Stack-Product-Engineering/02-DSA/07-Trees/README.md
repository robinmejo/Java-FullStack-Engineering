# Trees

## Traversals

- Preorder: node, left, right.
- Inorder: left, node, right.
- Postorder: left, right, node.
- Level order: breadth-first using a queue.

## Binary Search Tree

For a valid BST, values in the left subtree are less than the node and values in the right subtree are greater according to the chosen duplicate policy. Search cost is O(h), where h is height; an unbalanced tree can have h = n.

## Recursion Contract

State exactly what a recursive function returns. Example: `height(node)` returns 0 for null and `1 + max(leftHeight, rightHeight)` otherwise.

```java
static void inorder(Node node, List<Integer> output) {
    if (node == null) return;
    inorder(node.left, output);
    output.add(node.value);
    inorder(node.right, output);
}
```

For a BST with `4` as root, `2` as its left child, and `6` as its right child, inorder visits `2, 4, 6`. The call stack uses O(h) auxiliary space; traversal time is O(n). A skewed tree has h = n, so recursive depth can become a stack concern.

## Exercises

1. Implement preorder, inorder, postorder.
2. Find maximum depth and balanced status.
3. Validate BST bounds without relying only on parent-child comparisons.
4. Implement level-order traversal.
