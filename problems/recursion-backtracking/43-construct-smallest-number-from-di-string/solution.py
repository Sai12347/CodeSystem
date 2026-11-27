class Solution:
    def smallestNumber(self, pattern: str) -> str:
        n = len(pattern)
        stack: List[str] = []
        out: List[str] = []
        for i in range(n + 1):
            stack.append(str(i + 1))
            if i == n or pattern[i] == "I":
                while stack:
                    out.append(stack.pop())
        return "".join(out)
