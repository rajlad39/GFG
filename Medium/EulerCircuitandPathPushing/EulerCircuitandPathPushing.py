from collections import deque


class Solution:

    def isConnectedNonZero(self, V: int, adj: list[list[int]]) -> bool:
        start = -1
        for i in range(V):
            if len(adj[i]) > 0:
                start = i
                break

        if start == -1:
            return True

        visited = [False] * V
        queue = deque([start])
        visited[start] = True

        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    queue.append(v)

        for i in range(V):
            if len(adj[i]) > 0 and not visited[i]:
                return False

        return True

    def isEulerCircuit(self, adj: list[list[int]]) -> int:
        V = len(adj)
        if not self.isConnectedNonZero(V, adj):
            return 0

        odd_degree_count = 0
        for i in range(V):
            if len(adj[i]) % 2 != 0:
                odd_degree_count += 1

        if odd_degree_count == 0:
            return 2
        if odd_degree_count == 2:
            return 1
        return 0