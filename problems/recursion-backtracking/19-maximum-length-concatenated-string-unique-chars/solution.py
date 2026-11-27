class Solution:
    def maxLength(self, arr: List[str]) -> int:
        masks: List[int] = []
        lens: List[int] = []
        for s in arr:
            m = 0
            ok = True
            for ch in s:
                bit = 1 << (ord(ch) - 97)
                if m & bit:
                    ok = False
                    break
                m |= bit
            if ok:
                masks.append(m)
                lens.append(len(s))

        k = len(masks)
        suf = [0] * (k + 1)
        for i in range(k - 1, -1, -1):
            suf[i] = suf[i + 1] + lens[i]

        best = 0

        def dfs(idx: int, cur_mask: int, cur_len: int) -> None:
            nonlocal best
            if cur_len > best:
                best = cur_len
            if idx == k or cur_len + suf[idx] <= best or best == 26:
                return
            if (cur_mask & masks[idx]) == 0:
                dfs(idx + 1, cur_mask | masks[idx], cur_len + lens[idx])
            dfs(idx + 1, cur_mask, cur_len)

        dfs(0, 0, 0)
        return best
