class Solution:
    def countBoundedParentheses(self, n: int, maxDepth: int) -> int:
        def bt(opened: int, closed: int) -> int:
            depth = opened - closed
            if depth > maxDepth:
                return 0
            if opened == n and closed == n:
                return 1
            res = 0
            if opened < n and depth < maxDepth:
                res += bt(opened + 1, closed)
            if closed < opened:
                res += bt(opened, closed + 1)
            return res

        return bt(0, 0)
