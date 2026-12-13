from collections import deque

class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        in_degree = [0] * n

        for u in range(n):
            for v in adj[u]:
                in_degree[v] += 1

        # Peel off all nodes that cannot be part of a cycle
        q = deque(i for i in range(n) if in_degree[i] == 0)
        while q:
            u = q.popleft()
            for v in adj[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    q.append(v)

        # Measure remaining cycles
        visited = [False] * n
        max_cycle = -1

        for start in range(n):
            if in_degree[start] > 0 and not visited[start]:
                length = 0
                curr = start
                while not visited[curr]:
                    visited[curr] = True
                    length += 1
                    if not adj[curr]:
                        break
                    curr = adj[curr][0]
                max_cycle = max(max_cycle, length)

        return max_cycle