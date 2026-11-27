class Solution:
    def findSmallestMissingBinaryString(self, nums: List[str]) -> str:
        n = len(nums)
        present = set(nums)
        buf = ["0"] * n
        ans = ""

        def dfs(idx: int) -> bool:
            nonlocal ans
            if idx == n:
                cand = "".join(buf)
                if cand not in present:
                    ans = cand
                    return True
                return False
            buf[idx] = "0"
            if dfs(idx + 1):
                return True
            buf[idx] = "1"
            return dfs(idx + 1)

        dfs(0)
        return ans
