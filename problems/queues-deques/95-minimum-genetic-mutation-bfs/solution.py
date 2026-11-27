class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        from collections import deque
        valid = set(bank)
        if endGene not in valid:
            return -1
        q = deque([(startGene, 0)])
        seen = {startGene}
        while q:
            gene, d = q.popleft()
            if gene == endGene:
                return d
            for i in range(8):
                for ch in "ACGT":
                    if ch != gene[i]:
                        nxt = gene[:i] + ch + gene[i+1:]
                        if nxt in valid and nxt not in seen:
                            seen.add(nxt)
                            q.append((nxt, d + 1))
        return -1
