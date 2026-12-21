class Solution:
    def decodeArray(self, presum):
        if not presum:
            return []

        arr = [presum[0]]
        for i in range(1, len(presum)):
            arr.append(presum[i] - presum[i - 1])
        return arr