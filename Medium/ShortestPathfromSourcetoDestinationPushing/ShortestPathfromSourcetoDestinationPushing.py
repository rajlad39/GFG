
import heapq

class Solution:
    def shortestPath(self, adj, src, dest):

        V = len(adj)

        dist = [float('inf')] * (V + 1)
        dist[dest] = 0

        pq = [(0, dest)]

        # Dijkstra's algorithm from destination
        while pq:
            d, u = heapq.heappop(pq)

            if d > dist[u]:
                continue

            for v, w in adj[u - 1]:
                new_dist = d + w

                if new_dist < dist[v]:
                    dist[v] = new_dist
                    heapq.heappush(pq, (new_dist, v))

        # No path exists
        if dist[src] == float('inf'):
            return [-1]

        # Construct lexicographically smallest shortest path
        ans = [src]
        u = src

        while u != dest:
            candidates = []

            for v, w in adj[u - 1]:
                if w + dist[v] == dist[u]:
                    candidates.append(v)

            if not candidates:
                return [-1]

            u = min(candidates)
            ans.append(u)

        return ans
