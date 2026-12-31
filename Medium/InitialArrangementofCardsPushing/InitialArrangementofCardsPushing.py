class Solution:
    def rotation(self, n: int):
        # Fenwick tree storing 1 for available slots, 0 for removed slots
        bit = [0] * (n + 1)
        for i in range(1, n + 1):
            bit[i] = i & -i

        max_pow = 1 << (n.bit_length() - 1)

        def find_kth(target: int) -> int:
            # Returns 0-based index of target-th (1-based) available slot
            idx = 0
            step = max_pow
            while step:
                nxt = idx + step
                if nxt <= n and bit[nxt] < target:
                    target -= bit[nxt]
                    idx = nxt
                step >>= 1
            return idx

        def remove_slot(idx: int):
            i = idx + 1
            while i <= n:
                bit[i] -= 1
                i += i & -i

        ans = [0] * n
        cur = 0
        rem = n

        for k in range(1, n + 1):
            cur = (cur + k) % rem
            pos = find_kth(cur + 1)
            ans[pos] = k
            remove_slot(pos)
            rem -= 1

        return ans