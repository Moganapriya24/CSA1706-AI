
from collections import deque

n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

graph = {i: [] for i in range(1, n+1)}

for i in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

start = int(input("Enter starting node: "))

def bfs():
    visited = {start}
    q = deque([start])
    print("BFS:", end=" ")

    while q:
        node = q.popleft()
        print(node, end=" ")
        for v in graph[node]:
            if v not in visited:
                visited.add(v)
                q.append(v)

def dfs(node, visited):
    visited.add(node)
    print(node, end=" ")
    for v in graph[node]:
        if v not in visited:
            dfs(v, visited)

bfs()
print("\nDFS:", end=" ")
dfs(start, set())
