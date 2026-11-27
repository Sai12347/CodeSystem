class Solution:
    def maxScoreWords(self, words: List[str], letters: List[str], score: List[int]) -> int:
        avail = [0] * 26
        for ch in letters:
            avail[ord(ch) - 97] += 1

        w_cnt: List[List[int]] = []
        w_val: List[int] = []
        for w in words:
            cnt = [0] * 26
            val = 0
            ok = True
            for ch in w:
                idx = ord(ch) - 97
                cnt[idx] += 1
                if cnt[idx] > avail[idx]:
                    ok = False
                    break
                val += score[idx]
            if ok and val > 0:
                w_cnt.append(cnt)
                w_val.append(val)

        m = len(w_val)
        suf = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            suf[i] = suf[i + 1] + w_val[i]

        best = 0

        def dfs(idx: int, cur: int) -> None:
            nonlocal best
            if cur > best:
                best = cur
            if idx == m or cur + suf[idx] <= best:
                return
            cnt = w_cnt[idx]
            can = True
            for c in range(26):
                if cnt[c] > avail[c]:
                    can = False
                    break
            if can:
                for c in range(26):
                    avail[c] -= cnt[c]
                dfs(idx + 1, cur + w_val[idx])
                for c in range(26):
                    avail[c] += cnt[c]
            dfs(idx + 1, cur)

        dfs(0, 0)
        return best
