
# Graph Data Structure in Python

A beginner-friendly guide to learning Graph Data Structures, implementing graphs using Python, and solving common graph interview questions.

## Learning Roadmap

1. Introduction to Graphs
2. Graph Terminology
3. Linear vs Non-Linear Data Structures
4. Types of Graphs
   - Directed Graph
   - Undirected Graph
   - Weighted Graph
   - Unweighted Graph
5. Graph Representation
   - Adjacency Matrix
   - Adjacency List
6. Graph Implementation Using Python
7. BFS (Breadth-First Search)
8. DFS (Depth-First Search)
9. Cycle Detection
10. Connected Components
11. Shortest Path Algorithms
12. Graph Interview Questions

---

## 1. Introduction to Graphs

A Graph is a non-linear data structure consisting of two main components:

- **Vertex (Node):** Represents an individual object.
- **Edge:** Represents a connection between two vertices.

### Graph Terminology

| Term | Meaning |
|---|---|
| Vertex | Individual node |
| Edge | Connection between nodes |
| Adjacent Nodes | Nodes directly connected |
| Degree | Number of edges connected to a vertex |
| Path | Sequence of connected vertices |
| Cycle | Path that starts and ends at the same vertex |
| Connected Graph | Every vertex is reachable from every other vertex |

---

## 2. Linear vs Non-Linear Data Structures

### Linear Data Structure

Elements are arranged sequentially, one after another.

Examples:
- Array
- Linked List
- Stack
- Queue

### Non-Linear Data Structure

Elements are arranged in hierarchical or interconnected relationships.

Examples:
- Tree
- Graph
- Heap
- Trie

**Important:** Every tree is a graph, but every graph is not a tree.

---

## 3. Types of Graphs

### 3.1 Undirected Graph

An undirected graph has edges without direction.

Example:

A -- B

If A is connected to B, B is also connected to A.

### 3.2 Directed Graph

A directed graph has edges with a specific direction.

Example:

A → B

A connection from A to B does not automatically mean B connects to A.

### 3.3 Weighted Graph

A weighted graph assigns numerical values to edges.

Examples:
- Distance
- Cost
- Time
- Network latency

### 3.4 Unweighted Graph

An unweighted graph has no numerical values assigned to its edges.

It represents connections only.

---

## 4. Graph Representation

There are two major ways to represent graphs.

### 4.1 Adjacency Matrix

An adjacency matrix uses a 2D array to represent connections.

Example:

```python
graph = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]
```

Here:

- 1 means an edge exists.
- 0 means no edge exists.

### 4.2 Adjacency List

An adjacency list stores each node and its connected neighbours.

```python
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}
```

### Matrix vs List

| Feature | Matrix | List |
|---|---|---|
| Structure | 2D Array | Dictionary of Lists |
| Space | O(V²) | O(V + E) |
| Edge Checking | O(1) | O(degree) |
| Best For | Dense Graphs | Sparse Graphs |

---

## 5. Graph Implementation Using Python

Create an empty graph and add nodes and edges.

```python
graph = {}

def add_node(node):
    if node not in graph:
        graph[node] = []

def add_edge(u, v):
    add_node(u)
    add_node(v)

    graph[u].append(v)
    graph[v].append(u)

add_edge('A', 'B')
add_edge('A', 'C')
add_edge('B', 'D')
add_edge('C', 'D')

print(graph)
```

Output:

```python
{
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}
```

This implementation represents an undirected graph.

---

## 6. BFS (Breadth-First Search)

BFS is a graph traversal algorithm that visits nodes level by level.

It uses a Queue (FIFO - First In, First Out).

### Python Implementation

```python
from collections import deque

def bfs(graph, start):

    visited = set()
    queue = deque([start])

    visited.add(start)

    while queue:

        node = queue.popleft()

        print(node, end=" ")

        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)
                queue.append(neighbour)
```

### Example

```python
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}

bfs(graph, 0)
```

Output:

```text
0 1 2 3 4 5
```

### BFS Complexity

- Time Complexity: O(V + E)
- Space Complexity: O(V)

---

## 7. DFS (Depth-First Search)

DFS is a graph traversal algorithm that explores one path as deeply as possible before backtracking.

It uses:
- Stack
- Recursion

### Python Implementation

```python
def dfs(graph, start):

    visited = set()

    def traverse(node):

        if node in visited:
            return

        visited.add(node)

        print(node, end=" ")

        for neighbour in graph[node]:

            if neighbour not in visited:
                traverse(neighbour)

    traverse(start)
```

### Example

```python
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C']
}

dfs(graph, 'A')
```

Output:

```text
A B D E C F G
```

### DFS Complexity

- Time Complexity: O(V + E)
- Space Complexity: O(V)

---

## 8. BFS vs DFS

| Feature | BFS | DFS |
|---|---|---|
| Full Form | Breadth-First Search | Depth-First Search |
| Data Structure | Queue | Stack |
| Approach | Level by Level | Depth First |
| Backtracking | Not the main approach | Yes |
| Shortest Path | Unweighted Graphs | Not guaranteed |
| Time Complexity | O(V + E) | O(V + E) |

---

## 9. Top 5 Graph Interview Questions

### 1. BFS Traversal (Easy)

Given a graph and a starting node, return the BFS traversal.

Concepts:
- Queue
- Visited Set
- Adjacency List

### 2. DFS Traversal (Easy)

Traverse a graph using Depth-First Search.

Concepts:
- Recursion
- Stack
- Visited Set

### 3. Cycle Detection (Medium)

Determine whether an undirected graph contains a cycle.

Concepts:
- DFS
- Visited Set
- Parent Tracking

### 4. Number of Connected Components (Medium)

Count the number of separate connected groups in a graph.

Concepts:
- DFS
- BFS
- Graph Traversal

### 5. Number of Islands (Medium)

Given a 2D grid containing land (1) and water (0), count the number of islands.

Concepts:
- DFS
- BFS
- Matrix Traversal

---

## 10. Practice Checklist

- [ ] Understand Graph Terminology
- [ ] Understand Linear vs Non-Linear Data Structures
- [ ] Learn Directed and Undirected Graphs
- [ ] Learn Weighted and Unweighted Graphs
- [ ] Implement Adjacency Matrix
- [ ] Implement Adjacency List
- [ ] Implement Graph Using Python
- [ ] Practice BFS
- [ ] Practice DFS

- [ ] Solve Cycle Detection
- [ ] Solve Connected Components
- [ ] Solve Number of Islands

---

## Key Takeaways

1. A graph consists of vertices and edges.
2. Graphs are non-linear data structures.
3. Adjacency Matrix uses a 2D array.
4. Adjacency List stores connected neighbours.
5. BFS uses a Queue.
6. DFS uses a Stack or Recursion.
7. Both BFS and DFS have O(V + E) time complexity with an adjacency list.

**Goal:** Build a strong understanding of Graph Data Structures and become confident solving graph-based DSA interview questions using Python.
