def dfs(graph,start):
    visited=set()
    def traverse(node):
        if node in visited:
            return
        visited.add(node)
        print(node,end=" ")
        for neighbour in graph[node]:
            if neighbour not in visited:
                traverse(neighbour)
    traverse(start)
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