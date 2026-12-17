from collections import deque


class Solution:

    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        # A tree with V vertices must have exactly V - 1 edges
        if len(edges) != V - 1:
            return False

        # Single-vertex graph with 0 edges is a valid tree
        if V == 1:
            return True

        adj = [[] for _ in range(V)]
        for u, v in edges:
            # Self-loop immediately means a cycle
            if u == v:
                return False
            adj[u].append(v)
            adj[v].append(u)

        visited = [False] * V
        queue = deque([0])
        visited[0] = True
        visited_count = 1

        while queue:
            node = queue.popleft()
            for nxt in adj[node]:
                if not visited[nxt]:
                    visited[nxt] = True
                    visited_count += 1
                    queue.append(nxt)

        return visited_count == V