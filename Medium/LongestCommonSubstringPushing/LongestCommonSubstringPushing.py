class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        n, m = len(s1), len(s2)
        if n == 0 or m == 0:
            return 0

        dp = [0] * (m + 1)
        best = 0

        for i in range(1, n + 1):
            c1 = s1[i - 1]
            for j in range(m, 0, -1):
                if c1 == s2[j - 1]:
                    dp[j] = dp[j - 1] + 1
                    if dp[j] > best:
                        best = dp[j]
                else:
                    dp[j] = 0

        return best