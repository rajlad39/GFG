from collections import deque


class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)
        if n <= 1:
            return list(range(n))

        deg = [len(adj[u]) for u in range(n)]
        q = deque(u for u in range(n) if deg[u] == 1)
        remaining = n

        while remaining > 2:
            level_size = len(q)
            remaining -= level_size
            for _ in range(level_size):
                u = q.popleft()
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 1:
                        q.append(v)

        return list(q)

    minHeightRoots = minHeightRoot