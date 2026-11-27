class Solution:
    def distributeCookies(self, cookies: List[int], k: int) -> int:
        bags = sorted(cookies, reverse=True)
        n = len(bags)
        if k == n:
            return bags[0]
        loads = [0] * k
        best = [sum(bags)]

        def dfs(idx: int, zero_cnt: int) -> None:
            if n - idx < zero_cnt:
                return
            if idx == n:
                cur_max = max(loads)
                if cur_max < best[0]:
                    best[0] = cur_max
                return
            bag = bags[idx]
            seen = set()
            for c in range(k):
                if loads[c] in seen:
                    continue
                if loads[c] + bag >= best[0]:
                    continue
                seen.add(loads[c])
                was_zero = loads[c] == 0
                loads[c] += bag
                dfs(idx + 1, zero_cnt - (1 if was_zero else 0))
                loads[c] -= bag

        dfs(0, k)
        return best[0]
