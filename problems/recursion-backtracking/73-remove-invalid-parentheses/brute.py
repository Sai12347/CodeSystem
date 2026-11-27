class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
        def is_valid(st: str) -> bool:
            bal = 0
            for c in st:
                if c == "(":
                    bal += 1
                elif c == ")":
                    bal -= 1
                    if bal < 0:
                        return False
            return bal == 0

        level = {s}
        while level:
            valid = [st for st in level if is_valid(st)]
            if valid:
                return sorted(valid)
            nxt = set()
            for st in level:
                for i, c in enumerate(st):
                    if c in "()":
                        nxt.add(st[:i] + st[i + 1 :])
            level = nxt
        return [""]
