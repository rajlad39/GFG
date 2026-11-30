from collections import deque


class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        MOD = 10**9 + 7
        n = len(adj)

        in_degree = [0] * n
        for curr in range(n):
            for nxt in adj[curr]:
                in_degree[nxt] += 1

        queue = deque(i for i in range(n) if in_degree[i] == 0)
        dp = [0] * n
        dp[u] = 1

        while queue:
            curr = queue.popleft()
            ways = dp[curr]
            for nxt in adj[curr]:
                if ways:
                    dp[nxt] = (dp[nxt] + ways) % MOD
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    queue.append(nxt)

        return dp[v]