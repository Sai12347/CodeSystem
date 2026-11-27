class Solution:
    def minNumberOperations(self, target: List[int]) -> int:
        stack = [(0, len(target), 0)]
        ans = 0
        while stack:
            l, r, base = stack.pop()
            if l >= r:
                continue
            mn = min(target[l:r])
            ans += mn - base
            i = l
            while i < r:
                while i < r and target[i] == mn:
                    i += 1
                j = i
                while j < r and target[j] > mn:
                    j += 1
                if i < j:
                    stack.append((i, j, mn))
                i = j
        return ans
