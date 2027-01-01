# Graphs, BFS, DFS, Topological Sort, Shortest Path, MST & DSU

![Graph Traversal and Dijkstra](../../assets/dsa/graph-bfs-dfs-dijkstra.svg)

![Disjoint Set Union Path Compression](../../assets/dsa/dsu-path-compression.svg)

---

## Algorithm Selection Matrix

| Problem Goal | Weights | Algorithm | Time |
|---|---|---|---|
| Shortest path / min hops | Unweighted | **BFS** (Queue) | `O(V + E)` |
| Shortest path | Non-negative (`w >= 0`) | **Dijkstra** (`PriorityQueue`) | `O((V + E) log V)` |
| Shortest path / negative cycle detect | Negative edges allowed | **Bellman-Ford** | `O(V * E)` |
| All-pairs shortest path (`V <= 500`) | Any (no neg cycle) | **Floyd-Warshall** | `O(V^3)` |
| Dependency order / DAG cycle detect | Directed | **Kahn's Topo Sort** (in-degree BFS) | `O(V + E)` |
| Minimum Spanning Tree (MST) | Undirected weighted | **Kruskal (Sort + DSU)** or **Prim (Min-Heap)** | `O(E log E)` |
| Dynamic connectivity / components | Undirected | **DSU** (path compression + union by rank) | `O(α(V)) ≈ O(1)` |

## Kahn's Topological Sort (Course Schedule II — Java)
```java
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class TopoSort {
    public static int[] order(int numNodes, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < numNodes; i++) adj.add(new ArrayList<>());
        int[] indegree = new int[numNodes];
        for (int[] e : edges) { // e[1] -> e[0]
            adj.get(e[1]).add(e[0]);
            indegree[e[0]]++;
        }
        Deque<Integer> q = new ArrayDeque<>();
        for (int i = 0; i < numNodes; i++) if (indegree[i] == 0) q.offer(i);
        int[] res = new int[numNodes];
        int idx = 0;
        while (!q.isEmpty()) {
            int u = q.poll();
            res[idx++] = u;
            for (int v : adj.get(u)) {
                if (--indegree[v] == 0) q.offer(v);
            }
        }
        return idx == numNodes ? res : new int[0]; // cycle detected!
    }
}
```

## Disjoint Set Union (Compact Production-Ready Template)
```java
public class Dsu {
    private final int[] parent;
    private final int[] rank;
    private int components;

    public Dsu(int n) {
        parent = new int[n];
        rank = new int[n];
        components = n;
        for (int i = 0; i < n; i++) parent[i] = i;
    }

    public int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]); // path compression
        return parent[x];
    }

    public boolean union(int a, int b) {
        int ra = find(a), rb = find(b);
        if (ra == rb) return false;
        if (rank[ra] < rank[rb]) { int t = ra; ra = rb; rb = t; }
        parent[rb] = ra;
        if (rank[ra] == rank[rb]) rank[ra]++;
        components--;
        return true;
    }

    public int components() { return components; }
}
```
- **Classic gotchas:** Disconnected graphs (loop over all nodes!), Dijkstra stale entries (`if (d > dist[u]) continue;`!), undirected edges added in **both** directions, grid BFS marking `visited` *when enqueuing* (not when polling!).
