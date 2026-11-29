from collections import deque


class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        if u == v:
            return 0

        n = len(adj)
        dist = [-1] * n
        dist[u] = 0
        queue = deque([u])

        while queue:
            curr = queue.popleft()
            next_dist = dist[curr] + 1
            for nxt in adj[curr]:
                if dist[nxt] == -1:
                    if nxt == v:
                        return next_dist
                    dist[nxt] = next_dist
                    queue.append(nxt)

        return -1