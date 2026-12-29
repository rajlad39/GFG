from collections import Counter

class Solution:
    def minSubsets(self, arr):
        if not arr:
            return 0
        return max(Counter(arr).values())