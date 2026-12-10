from collections import deque


class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        if n < 3:
            return -1

        inf = 10**9
        ans = inf

        for start in range(n):
            dist = [-1] * n
            parent = [-1] * n
            dist[start] = 0
            q = deque([start])

            while q:
                curr = q.popleft()
                d_curr = dist[curr]
                if d_curr * 2 + 1 >= ans:
                    break

                p_curr = parent[curr]
                for nxt in adj[curr]:
                    if dist[nxt] == -1:
                        dist[nxt] = d_curr + 1
                        parent[nxt] = curr
                        q.append(nxt)
                    elif nxt != p_curr:
                        cycle_len = d_curr + dist[nxt] + 1
                        if cycle_len < ans:
                            ans = cycle_len
                            if ans == 3:
                                return 3

        return -1 if ans == inf else ans

    shortestCycle = shortCycle