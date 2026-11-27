class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:
        n = len(people)
        arr = sorted(people, key=lambda p: (p[0], -p[1]))
        bit = [0] * (n + 1)
        for i in range(1, n + 1):
            bit[i] += 1
            j = i + (i & -i)
            if j <= n:
                bit[j] += bit[i]
        res = [None] * n
        max_bit = 1
        while (max_bit << 1) <= n:
            max_bit <<= 1
        for p in arr:
            target = p[1] + 1
            idx = 0
            step = max_bit
            while step > 0:
                nxt = idx + step
                if nxt <= n and bit[nxt] < target:
                    target -= bit[nxt]
                    idx = nxt
                step >>= 1
            pos = idx  # 0-based slot = (idx + 1) - 1
            res[pos] = p
            u = pos + 1
            while u <= n:
                bit[u] -= 1
                u += u & -u
        return res
