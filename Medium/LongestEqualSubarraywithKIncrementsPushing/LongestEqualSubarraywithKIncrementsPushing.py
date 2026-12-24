from collections import deque

class Solution:
    def longestEqualK(self, arr, k):
        n = len(arr)
        max_dq = deque()  # stores indices in decreasing order of arr[idx]
        left = 0
        window_sum = 0
        best = 0

        for right in range(n):
            val = arr[right]
            window_sum += val

            while max_dq and arr[max_dq[-1]] <= val:
                max_dq.pop()
            max_dq.append(right)

            while left <= right:
                max_val = arr[max_dq[0]]
                length = right - left + 1
                cost = max_val * length - window_sum
                if cost <= k:
                    break
                window_sum -= arr[left]
                left += 1
                if max_dq and max_dq[0] < left:
                    max_dq.popleft()

            best = max(best, right - left + 1)

        return best