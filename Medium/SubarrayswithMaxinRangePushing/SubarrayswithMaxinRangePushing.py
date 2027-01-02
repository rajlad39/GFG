class Solution:
    def countSubarrays(self, arr, l, r):
        def count_at_most(bound: int) -> int:
            total = 0
            streak = 0
            for x in arr:
                if x <= bound:
                    streak += 1
                    total += streak
                else:
                    streak = 0
            return total

        return count_at_most(r) - count_at_most(l - 1)