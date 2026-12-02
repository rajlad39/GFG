from collections import deque


class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        color = [-1] * n

        for start in range(n):
            if color[start] != -1:
                continue

            color[start] = 0
            queue = deque([start])

            while queue:
                curr = queue.popleft()
                next_color = 1 - color[curr]
                for nxt in adj[curr]:
                    if color[nxt] == -1:
                        color[nxt] = next_color
                        queue.append(nxt)
                    elif color[nxt] == color[curr]:
                        return False

        return True
        