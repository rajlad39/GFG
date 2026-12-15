from collections import deque

class Solution:
    # Function to find the level of node X.
    def nodeLevel(self, adj, X):
        if X == 0:
            return 0

        V = len(adj)
        visited = [False] * V
        visited[0] = True
        queue = deque([(0, 0)])  # (current_vertex, current_level)

        while queue:
            curr, level = queue.popleft()

            for neighbor in adj[curr]:
                if not visited[neighbor]:
                    if neighbor == X:
                        return level + 1
                    visited[neighbor] = True
                    queue.append((neighbor, level + 1))

        return -1