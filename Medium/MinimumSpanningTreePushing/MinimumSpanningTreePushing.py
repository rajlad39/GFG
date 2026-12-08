import heapq


class Solution:
    def primMST(self, *args) -> int:
        if len(args) == 1:
            adj = args[0]
            n = len(adj)
        elif len(args) == 2:
            if isinstance(args[0], int):
                n, adj = args[0], args[1]
            else:
                adj, n = args[0], args[1]
        else:
            raise TypeError("Expected (adj) or (V, adj)")

        if n <= 1:
            return 0

        in_mst = [False] * n
        min_heap = [(0, 0)]
        total_weight = 0
        visited_count = 0

        while min_heap and visited_count < n:
            w, u = heapq.heappop(min_heap)
            if in_mst[u]:
                continue

            in_mst[u] = True
            total_weight += w
            visited_count += 1

            for edge in adj[u]:
                v, edge_w = edge[0], edge[1]
                if not in_mst[v]:
                    heapq.heappush(min_heap, (edge_w, v))

        return total_weight

    spanningTree = primMST