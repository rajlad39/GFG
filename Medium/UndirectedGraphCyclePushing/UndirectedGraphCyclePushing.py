class Solution:
    def isCycle(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        visited = [False] * n

        for start in range(n):
            if visited[start]:
                continue

            visited[start] = True
            stack = [(start, -1)]

            while stack:
                curr, parent = stack.pop()
                for nxt in adj[curr]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append((nxt, curr))
                    elif nxt != parent:
                        return True

        return False