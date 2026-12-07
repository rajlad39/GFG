class Solution:
    def findCheapestCost(
        self, n: int, edges: list[list[int]], src: int, dst: int, k: int
    ) -> int:
        if src == dst:
            return 0

        inf = 10**18
        dist = [inf] * n
        dist[src] = 0

        for _ in range(k + 1):
            prev = dist[:]
            updated = False
            for u, v, w in edges:
                if prev[u] != inf and prev[u] + w < dist[v]:
                    dist[v] = prev[u] + w
                    updated = True
            if not updated:
                break

        return -1 if dist[dst] == inf else dist[dst]