class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        n = len(num)
        MAX_INT = (1 << 31) - 1
        for i in range(1, min(11, n)):
            if num[0] == "0" and i > 1:
                break
            first = int(num[:i])
            if first > MAX_INT:
                break
            for j in range(i + 1, min(i + 11, n)):
                if num[i] == "0" and j - i > 1:
                    break
                second = int(num[i:j])
                if second > MAX_INT:
                    break
                seq = [first, second]
                k = j
                ok = True
                while k < n:
                    nxt_val = seq[-2] + seq[-1]
                    if nxt_val > MAX_INT:
                        ok = False
                        break
                    nxt_str = str(nxt_val)
                    if not num.startswith(nxt_str, k):
                        ok = False
                        break
                    seq.append(nxt_val)
                    k += len(nxt_str)
                if ok and len(seq) >= 3:
                    return seq
        return []
