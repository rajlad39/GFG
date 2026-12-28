class Solution:
    def subarrayRanges(self, arr):
        n = len(arr)

        def sum_extremes(is_max: bool) -> int:
            left = [0] * n
            right = [0] * n
            stack = []

            # Previous boundary
            for i in range(n):
                while stack and (
                    arr[stack[-1]] < arr[i] if is_max else arr[stack[-1]] > arr[i]
                ):
                    stack.pop()
                left[i] = i + 1 if not stack else i - stack[-1]
                stack.append(i)

            stack.clear()

            # Next boundary (inclusive of ties to prevent double counting)
            for i in range(n - 1, -1, -1):
                while stack and (
                    arr[stack[-1]] <= arr[i] if is_max else arr[stack[-1]] >= arr[i]
                ):
                    stack.pop()
                right[i] = n - i if not stack else stack[-1] - i
                stack.append(i)

            return sum(arr[i] * left[i] * right[i] for i in range(n))

        return sum_extremes(True) - sum_extremes(False)