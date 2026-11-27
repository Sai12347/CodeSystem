class Solution:
    def minNumberOperations(self, target: List[int]) -> int:
        stack = [(0, len(target) - 1, 0)]
        ops = 0
        while stack:
            l, r, base = stack.pop()
            mn = min(target[l : r + 1])
            ops += mn - base
            cur = l
            while cur <= r:
                if target[cur] == mn:
                    cur += 1
                    continue
                seg_l = cur
                while cur <= r and target[cur] > mn:
                    cur += 1
                stack.append((seg_l, cur - 1, mn))
        return ops
