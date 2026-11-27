class Solution:
    def addOperators(self, num: str, target: int) -> List[str]:
        n = len(num)
        res = []

        def eval_tokens(nums: List[int], ops: List[str]) -> int:
            # Independent two-pass evaluator: collapse '*' first, then '+' and '-'
            vals = [nums[0]]
            add_ops = []
            for op, v in zip(ops, nums[1:]):
                if op == "*":
                    vals[-1] *= v
                else:
                    add_ops.append(op)
                    vals.append(v)
            total = vals[0]
            for op, v in zip(add_ops, vals[1:]):
                total = total + v if op == "+" else total - v
            return total

        def dfs(idx: int, nums: List[int], ops: List[str], parts: List[str]) -> None:
            if idx == n:
                if eval_tokens(nums, ops) == target:
                    res.append("".join(parts))
                return
            for end in range(idx + 1, n + 1):
                if num[idx] == "0" and end - idx > 1:
                    break
                piece = num[idx:end]
                v = int(piece)
                if idx == 0:
                    nums.append(v)
                    parts.append(piece)
                    dfs(end, nums, ops, parts)
                    nums.pop()
                    parts.pop()
                else:
                    for op in ("+", "-", "*"):
                        ops.append(op)
                        nums.append(v)
                        parts.append(op)
                        parts.append(piece)
                        dfs(end, nums, ops, parts)
                        ops.pop()
                        nums.pop()
                        parts.pop()
                        parts.pop()

        dfs(0, [], [], [])
        return res
