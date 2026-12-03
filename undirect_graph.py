graph={}
def add_node(Node):
    if Node not in graph:
        graph[Node]=[]
def add_edge(u,v):
    add_node(u)
    add_node(v)
    graph[u].append(v)
    graph[v].append(u)
print(graph)

add_edge('A', 'B')
add_edge('A', 'C')
add_edge('B', 'D')
add_edge('C', 'D')
print(graph)

# this is the undirect_graph
