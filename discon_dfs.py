def dfs(graph):
    visited = set()

    for start in graph:

        if start not in visited:

            stack = [start]

            while stack:
                node = stack.pop()

                if node not in visited:
                    visited.add(node)
                    print(node, end=" ")

                    for neighbour in graph[node]:
                        if neighbour not in visited:
                            stack.append(neighbour)


graph = {
    'A': ['B'],
    'B': ['A'],
    'D': ['E'],
    'E': ['D'],
    'G': []
}

dfs(graph)