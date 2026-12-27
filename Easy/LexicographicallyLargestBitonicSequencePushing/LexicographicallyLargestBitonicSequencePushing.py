class Solution:
    def bitonicArray(self, n: int, l: int, r: int):
        span = r - l
        max_len = 2 * span + 1
        if n > max_len or span == 0:
            return [-1]

        p = max(1, (n - 1) - span)
        if p > n - 2:
            return [-1]

        res = []
        # Strictly increasing up to peak r at index p
        for i in range(p + 1):
            res.append(r - (p - i))

        # Strictly decreasing from r - 1 to the end
        for i in range(1, n - p):
            res.append(r - i)

        return res