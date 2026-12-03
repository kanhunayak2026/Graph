from collections import deque
def bfs(graph):
    visited=set()
    for node in graph:
        if node not in visited:
            queue=deque([node])
            visited.add(node)
            while queue:
                current=queue.popleft()
                print(current, end=" ")
                for neighbour in graph[current]:
                    if neighbour not in visited:
                        visited.add(neighbour)
                        queue.append(neighbour)
graph = {
    0: [1],
    1: [0],
    2: [3],
    3: [2],
    4: []
}

bfs(graph)


