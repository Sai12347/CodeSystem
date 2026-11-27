class Solution:
    def punishmentNumber(self, n: int) -> int:
        total = 0
        for i in range(1, n + 1):
            s = str(i * i)
            L = len(s)
            ok = False
            for mask in range(1 << (L - 1)):
                part_sum = 0
                cur = int(s[0])
                for b in range(L - 1):
                    if (mask >> b) & 1:
                        part_sum += cur
                        cur = int(s[b + 1])
                    else:
                        cur = cur * 10 + int(s[b + 1])
                part_sum += cur
                if part_sum == i:
                    ok = True
                    break
            if ok:
                total += i * i
        return total
