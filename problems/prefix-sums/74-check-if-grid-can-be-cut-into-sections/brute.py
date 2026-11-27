class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        def check_axis(ivs):
            cands = sorted(set(e for _, e in ivs))
            valid = []
            for c in cands:
                if any(s < c < e for s, e in ivs):
                    continue
                has_left = any(e <= c for _, e in ivs)
                has_right = any(s >= c for s, _ in ivs)
                if has_left and has_right:
                    valid.append(c)
            if len(valid) < 2:
                return False
            c1, c2 = valid[0], valid[-1]
            return any(c1 <= s and e <= c2 for s, e in ivs)

        xs = [(r[0], r[2]) for r in rectangles]
        ys = [(r[1], r[3]) for r in rectangles]
        return check_axis(xs) or check_axis(ys)
