class Solution:
    def splitString(self, s: str) -> bool:
        # Independent deterministic prefix matcher after choosing the first number
        n = len(s)
        for i in range(1, n):
            cur = int(s[:i])
            pos = i
            while pos < n:
                target = cur - 1
                if target < 0:
                    break
                if target == 0:
                    if all(ch == "0" for ch in s[pos:]):
                        pos = n
                    break
                while pos < n and s[pos] == "0":
                    pos += 1
                t_str = str(target)
                if not s.startswith(t_str, pos):
                    break
                pos += len(t_str)
                cur = target
            if pos == n:
                return True
        return False
