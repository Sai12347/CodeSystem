class Solution:
    def countMergeComparisons(self, nums: List[int]) -> int:
        def rec(a: List[int]):
            n = len(a)
            if n <= 1:
                return a, 0
            left_len = (n + 1) // 2
            left, c1 = rec(a[:left_len])
            right, c2 = rec(a[left_len:])
            merged = []
            i = j = 0
            c = c1 + c2
            while i < len(left) and j < len(right):
                c += 1
                if left[i] <= right[j]:
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1
            merged.extend(left[i:])
            merged.extend(right[j:])
            return merged, c

        _, total = rec(list(nums))
        return total
