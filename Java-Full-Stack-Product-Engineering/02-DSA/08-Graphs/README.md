# Graphs

## Representations

- Adjacency list: O(V + E) storage; suited to sparse graphs.
- Adjacency matrix: O(V²) storage and O(1) edge lookup; suited to dense or small graphs.

## BFS and DFS

BFS explores by distance layers and finds shortest path length in an unweighted graph. DFS explores paths and supports components, cycle detection, and topological algorithms.

Mark a vertex visited when enqueuing in BFS to avoid repeated queue entries.

```java
static List<Integer> bfs(List<List<Integer>> graph, int start) {
    boolean[] visited = new boolean[graph.size()];
    Queue<Integer> queue = new ArrayDeque<>();
    List<Integer> order = new ArrayList<>();
    visited[start] = true;
    queue.add(start);

    while (!queue.isEmpty()) {
        int vertex = queue.remove();
        order.add(vertex);
        for (int neighbor : graph.get(vertex)) {
            if (!visited[neighbor]) {
                visited[neighbor] = true;
                queue.add(neighbor);
            }
        }
    }
    return order;
}
```

Marking `visited` before enqueue prevents a vertex reachable from multiple parents from entering the queue repeatedly. With adjacency lists the traversal takes O(V + E); the queue and visited array use O(V) extra space.

## Topological Ordering

A directed acyclic graph can be topologically ordered. Kahn's algorithm repeatedly processes zero-indegree nodes; if fewer than V nodes are emitted, a cycle exists.

## Complexity

Adjacency-list BFS/DFS is O(V + E) time and O(V + E) storage including graph representation.

## Exercises

1. Count connected components.
2. Test whether a graph is bipartite.
3. Find shortest path in an unweighted graph.
4. Detect a cycle in directed and undirected graphs.
