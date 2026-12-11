from collections import deque


class Solution:
    def diameter(self, adj: list[list[int]]) -> int:
        n = len(adj)
        if n <= 1:
            return 0

        def bfs(start: int) -> tuple[int, int]:
            dist = [-1] * n
            dist[start] = 0
            q = deque([start])
            farthest_node = start
            max_dist = 0

            while q:
                u = q.popleft()
                d_u = dist[u]
                if d_u > max_dist:
                    max_dist = d_u
                    farthest_node = u

                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = d_u + 1
                        q.append(v)

            return farthest_node, max_dist

        endpoint, _ = bfs(0)
        _, ans = bfs(endpoint)
        return ans