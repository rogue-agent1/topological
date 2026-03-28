#!/usr/bin/env python3
"""Topological sort — Kahn's BFS and DFS approaches."""
import sys, collections
def kahn(graph, nodes):
    indeg = {n: 0 for n in nodes}
    for u in graph:
        for v in graph[u]: indeg[v] = indeg.get(v, 0) + 1
    q = collections.deque(n for n in nodes if indeg.get(n, 0) == 0)
    order = []
    while q:
        u = q.popleft(); order.append(u)
        for v in graph.get(u, []):
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return order if len(order) == len(nodes) else None
def dfs_sort(graph, nodes):
    visited = set(); order = []; has_cycle = [False]
    def dfs(u, path):
        if u in path: has_cycle[0] = True; return
        if u in visited: return
        path.add(u); visited.add(u)
        for v in graph.get(u, []): dfs(v, path)
        path.remove(u); order.append(u)
    for n in nodes: dfs(n, set())
    return list(reversed(order)) if not has_cycle[0] else None
def cli():
    graph = {"A":["B","C"],"B":["D"],"C":["D"],"D":["E"],"E":[]}
    nodes = list(graph.keys())
    print(f"  Kahn: {kahn(graph, nodes)}")
    print(f"  DFS:  {dfs_sort(graph, nodes)}")
if __name__ == "__main__": cli()
