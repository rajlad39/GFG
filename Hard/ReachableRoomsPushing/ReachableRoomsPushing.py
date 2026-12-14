from collections import deque


class Solution:
    def reachableRooms(self, n, gates):
        adj = [[] for _ in range(n + 1)]
        rev_adj = [[] for _ in range(n + 1)]

        for u, v in gates:
            adj[u].append(v)
            rev_adj[v].append(u)

        # Step 1: Iterative DFS on reversed graph to find the last finished vertex
        visited = [False] * (n + 1)
        candidate = -1

        for start in range(1, n + 1):
            if not visited[start]:
                stack = [(start, 0)]
                visited[start] = True
                while stack:
                    node, idx = stack[-1]
                    if idx < len(rev_adj[node]):
                        stack[-1] = (node, idx + 1)
                        nxt = rev_adj[node][idx]
                        if not visited[nxt]:
                            visited[nxt] = True
                            stack.append((nxt, 0))
                    else:
                        stack.pop()
                        candidate = node

        # Step 2: Verify candidate can reach all n rooms in the reversed graph
        visited = [False] * (n + 1)
        queue = deque([candidate])
        visited[candidate] = True
        reached_count = 0

        while queue:
            curr = queue.popleft()
            reached_count += 1
            for nxt in rev_adj[curr]:
                if not visited[nxt]:
                    visited[nxt] = True
                    queue.append(nxt)

        if reached_count != n:
            return 0

        # Step 3: Count all rooms in candidate's SCC via the original graph
        visited = [False] * (n + 1)
        queue = deque([candidate])
        visited[candidate] = True
        ans = 0

        while queue:
            curr = queue.popleft()
            ans += 1
            for nxt in adj[curr]:
                if not visited[nxt]:
                    visited[nxt] = True
                    queue.append(nxt)

        return ans