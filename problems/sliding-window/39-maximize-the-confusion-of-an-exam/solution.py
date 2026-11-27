class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        l = 0
        cnt_t = cnt_f = 0
        best = 0
        for r, ch in enumerate(answerKey):
            if ch == "T":
                cnt_t += 1
            else:
                cnt_f += 1
            while cnt_t > k and cnt_f > k:
                if answerKey[l] == "T":
                    cnt_t -= 1
                else:
                    cnt_f -= 1
                l += 1
            if r - l + 1 > best:
                best = r - l + 1
        return best
