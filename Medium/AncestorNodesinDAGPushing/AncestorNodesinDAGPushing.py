from collections import deque


class Solution:
    def getAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        n = len(adj)
        indegree = [0] * n
        for u in range(n):
            for v in adj[u]:
                indegree[v] += 1

        anc_mask = [0] * n
        q = deque(i for i in range(n) if indegree[i] == 0)

        while q:
            u = q.popleft()
            propagated = anc_mask[u] | (1 << u)
            for v in adj[u]:
                anc_mask[v] |= propagated
                indegree[v] -= 1
                if indegree[v] == 0:
                    q.append(v)

        ans: list[list[int]] = []
        for i in range(n):
            mask = anc_mask[i]
            ans.append([a for a in range(n) if (mask >> a) & 1])

        return ans

    ancestors = getAncestors
    findAncestors = getAncestors