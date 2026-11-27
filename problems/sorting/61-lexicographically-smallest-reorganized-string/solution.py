class Solution:
    def lexSmallestReorganize(self, s: str) -> str:
        n = len(s)
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        if max(cnt) > (n + 1) // 2:
            return ""
        # Max-heap of (-count, char_idx) with lazy invalidation
        max_heap = [(-cnt[c], c) for c in range(26) if cnt[c] > 0]
        heapq.heapify(max_heap)
        res: List[str] = []
        prev = -1
        for pos in range(n):
            rem = n - pos
            while max_heap and -max_heap[0][0] != cnt[max_heap[0][1]]:
                heapq.heappop(max_heap)
            forced = -1
            if rem % 2 == 1 and max_heap and -max_heap[0][0] == (rem + 1) // 2:
                forced = max_heap[0][1]
            if forced != -1:
                pick = forced
            else:
                pick = -1
                for c in range(26):
                    if cnt[c] > 0 and c != prev:
                        pick = c
                        break
            res.append(chr(97 + pick))
            cnt[pick] -= 1
            if cnt[pick] > 0:
                heapq.heappush(max_heap, (-cnt[pick], pick))
            prev = pick
        return "".join(res)
