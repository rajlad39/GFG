class Solution:
    def minTime(self, times):
        n = len(times)
        if n == 0:
            return 0
        times.sort()

        total = 0
        while n >= 4:
            opt1 = times[n - 1] + times[0] + times[n - 2] + times[0]
            opt2 = times[1] + times[0] + times[n - 1] + times[1]
            total += min(opt1, opt2)
            n -= 2

        if n == 3:
            total += times[0] + times[1] + times[2]
        elif n == 2:
            total += times[1]
        else:
            total += times[0]

        return total