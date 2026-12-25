class Solution:
    def findNthTerm(self, n, arr):
        MOD = 10**9 + 7
        PHI = MOD - 1
        k = len(arr)

        if n < k:
            return arr[n] % MOD

        w = [0] * (n + 1)
        w[n] = 1
        diff = [0] * (n + 1)
        cur = 0

        for i in range(n, k - 1, -1):
            cur = (cur + diff[i]) % PHI
            w[i] = (w[i] + cur) % PHI
            if i - 1 >= 0:
                diff[i - 1] = (diff[i - 1] + w[i]) % PHI
            if i - k - 1 >= 0:
                diff[i - k - 1] = (diff[i - k - 1] - w[i]) % PHI

        for i in range(k - 1, -1, -1):
            cur = (cur + diff[i]) % PHI
            w[i] = (w[i] + cur) % PHI

        ans = 1
        for j in range(k):
            ans = (ans * pow(arr[j], w[j], MOD)) % MOD

        return ans