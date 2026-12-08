def has_cycle(graph):
    visited=set()
    def dfs(node,parent):
        visited.add(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                
                
    for node in graph:
        if node not in visited:
            if