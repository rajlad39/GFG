class Solution:
    def minDeques(self, arr):
        rank = {val: i for i, val in enumerate(sorted(arr))}
        # Map endpoint rank -> deque id
        left_map = {}
        right_map = {}
        deques = 0

        for x in arr:
            r = rank[x]
            if (r + 1) in left_map:
                # Attach to front of deque starting at r + 1
                old_left = r + 1
                deque_id = left_map.pop(old_left)
                left_map[r] = deque_id
            elif (r - 1) in right_map:
                # Attach to back of deque ending at r - 1
                old_right = r - 1
                deque_id = right_map.pop(old_right)
                right_map[r] = deque_id
            else:
                # Start a new deque
                deques += 1
                left_map[r] = deques
                right_map[r] = deques

        return deques