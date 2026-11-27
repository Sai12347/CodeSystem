class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        block = 1 << (n - 1)
        if k > 3 * block:
            return ""
        k -= 1
        chars = ["a", "b", "c"]
        out = [chars[k // block]]
        k %= block
        for _ in range(n - 1):
            block >>= 1
            opts = [c for c in chars if c != out[-1]]
            out.append(opts[k // block])
            k %= block
        return "".join(out)
