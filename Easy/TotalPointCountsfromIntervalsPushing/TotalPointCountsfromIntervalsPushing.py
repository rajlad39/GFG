class Solution:
    def pointCounts(self, n, intervals):
        diff = [0] * (n + 1)

        for l, r, count in intervals:
            diff[l] += count
            if r + 1 < n:
                diff[r + 1] -= count

        res = [0] * n
        running = 0
        for i in range(n):
            running += diff[i]
            res[i] = running

        return res