import heapq


class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        inf = 10**18
        edges: list[tuple[int, int, int, int]] = []  # (eid, u, v, w)
        graph: list[list[tuple[int, int, int]]] = [[] for _ in range(n)]  # (v, w, eid)

        eid = 0
        for u in range(n):
            for entry in adj[u]:
                v, w = entry[0], entry[1]
                if u < v:
                    edges.append((eid, u, v, w))
                    graph[u].append((v, w, eid))
                    graph[v].append((u, w, eid))
                    eid += 1

        ans = inf

        for target_eid, u, v, w in edges:
            dist = [inf] * n
            dist[u] = 0
            pq: list[tuple[int, int]] = [(0, u)]

            while pq:
                d, curr = heapq.heappop(pq)
                if d > dist[curr]:
                    continue
                if curr == v:
                    ans = min(ans, d + w)
                    break

                for nxt, edge_w, cur_eid in graph[curr]:
                    if cur_eid == target_eid:
                        continue
                    nd = d + edge_w
                    if nd < dist[nxt]:
                        dist[nxt] = nd
                        heapq.heappush(pq, (nd, nxt))

        return -1 if ans == inf else ans