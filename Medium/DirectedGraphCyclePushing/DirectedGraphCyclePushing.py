class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        # 0 = unvisited, 1 = visiting (on active path), 2 = visited (done)
        state = [0] * n

        for start in range(n):
            if state[start] != 0:
                continue

            state[start] = 1
            stack = [[start, 0]]

            while stack:
                node, idx = stack[-1]
                neighbors = adj[node]

                if idx < len(neighbors):
                    stack[-1][1] += 1
                    nxt = neighbors[idx]
                    if state[nxt] == 1:
                        return True
                    if state[nxt] == 0:
                        state[nxt] = 1
                        stack.append([nxt, 0])
                else:
                    state[node] = 2
                    stack.pop()

        return False