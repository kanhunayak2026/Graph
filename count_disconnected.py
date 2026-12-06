def count_comp(graph):
    visited=set()
    count=0
    def dfs(node):
        visited.add(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                dfs(neighbour)
    for node in graph:
        if node not in visited:
            count+=1
            dfs(node)
    return count
graph = {
    0: [1, 2],
    1: [0],
    2: [0],
    3: [4],
    4: [3],
    5: []
}
print(count_comp(graph))