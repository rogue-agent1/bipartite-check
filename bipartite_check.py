#!/usr/bin/env python3
"""bipartite_check - Check if graph is bipartite and find 2-coloring."""
import argparse, json
from collections import deque

def is_bipartite(graph: dict) -> tuple:
    color = {}
    for start in graph:
        if start in color: continue
        queue = deque([start]); color[start] = 0
        while queue:
            u = queue.popleft()
            for v in graph.get(u, []):
                if v not in color:
                    color[v] = 1 - color[u]; queue.append(v)
                elif color[v] == color[u]:
                    return False, {}, (u, v)
    sets = {0: [], 1: []}
    for v, c in color.items(): sets[c].append(v)
    return True, sets, None

def main():
    p = argparse.ArgumentParser(description="Bipartite check")
    p.add_argument("file", help="JSON adjacency list")
    args = p.parse_args()
    graph = json.loads(open(args.file).read())
    bip, sets, conflict = is_bipartite(graph)
    if bip:
        print("Graph IS bipartite")
        print(f"  Set A: {sorted(sets[0])}")
        print(f"  Set B: {sorted(sets[1])}")
    else:
        print(f"Graph is NOT bipartite (conflict at edge {conflict})")

if __name__ == "__main__":
    main()
