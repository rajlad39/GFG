
class Solution:
    def countSCC(self, adj):
        n = len(adj)

        visited = [False] * n
        order = []

        # First DFS: Find finishing order
        for start in range(n):
            if visited[start]:
                continue

            visited[start] = True
            stack = [[start, 0]]

            while stack:
                node, idx = stack[-1]

                if idx < len(adj[node]):
                    neighbor = adj[node][idx]
                    stack[-1][1] += 1

                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append([neighbor, 0])
                else:
                    stack.pop()
                    order.append(node)

        # Create reversed graph
        rev = [[] for _ in range(n)]

        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)

        # Second DFS: Count SCCs
        visited = [False] * n
        count = 0

        for start in reversed(order):
            if visited[start]:
                continue

            count += 1
            visited[start] = True
            stack = [start]

            while stack:
                node = stack.pop()

                for neighbor in rev[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)

        return count
