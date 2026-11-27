class Solution:
    def addOperators(self, num: str, target: int) -> List[str]:
        n = len(num)
        res: List[str] = []

        def dfs(idx: int, cur_val: int, last_term: int, expr: List[str]) -> None:
            if idx == n:
                if cur_val == target:
                    res.append("".join(expr))
                return
            for end in range(idx + 1, n + 1):
                if num[idx] == "0" and end - idx > 1:
                    break
                piece = num[idx:end]
                val = int(piece)
                if idx == 0:
                    expr.append(piece)
                    dfs(end, val, val, expr)
                    expr.pop()
                else:
                    expr.append("+")
                    expr.append(piece)
                    dfs(end, cur_val + val, val, expr)
                    expr.pop()
                    expr.pop()

                    expr.append("-")
                    expr.append(piece)
                    dfs(end, cur_val - val, -val, expr)
                    expr.pop()
                    expr.pop()

                    expr.append("*")
                    expr.append(piece)
                    dfs(end, cur_val - last_term + last_term * val, last_term * val, expr)
                    expr.pop()
                    expr.pop()

        dfs(0, 0, 0, [])
        return res
