class Solution:
    def graphColoring(self, adj: list[list[int]], m: int) -> bool:
        v = len(adj)
        color = [0] * v

        def is_safe(node: int, c: int) -> bool:
            for nxt in adj[node]:
                if color[nxt] == c:
                    return False
            return True

        def backtrack(node: int) -> bool:
            if node == v:
                return True

            for c in range(1, m + 1):
                if is_safe(node, c):
                    color[node] = c
                    if backtrack(node + 1):
                        return True
                    color[node] = 0

            return False

        return backtrack(0)