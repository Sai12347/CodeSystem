class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        nums = [int(x) for x in re.split(r"[+\-*]", expression)]
        ops = [ch for ch in expression if ch in "+-*"]

        def dfs(l: int, r: int) -> List[int]:
            if l == r:
                return [nums[l]]
            out = []
            for mid in range(l, r):
                op = ops[mid]
                for a in dfs(l, mid):
                    for b in dfs(mid + 1, r):
                        if op == "+":
                            out.append(a + b)
                        elif op == "-":
                            out.append(a - b)
                        else:
                            out.append(a * b)
            return out

        return dfs(0, len(nums) - 1)
