class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        memo: dict[str, List[int]] = {}

        def solve(expr: str) -> List[int]:
            if expr in memo:
                return memo[expr]
            res: List[int] = []
            for i, ch in enumerate(expr):
                if ch in "+-*":
                    left = solve(expr[:i])
                    right = solve(expr[i + 1 :])
                    for a in left:
                        for b in right:
                            if ch == "+":
                                res.append(a + b)
                            elif ch == "-":
                                res.append(a - b)
                            else:
                                res.append(a * b)
            if not res:
                res.append(int(expr))
            memo[expr] = res
            return res

        return solve(expression)
