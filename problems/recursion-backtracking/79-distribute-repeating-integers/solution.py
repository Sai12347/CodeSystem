class Solution:
    def canDistribute(self, nums: List[int], quantity: List[int]) -> bool:
        min_q = min(quantity)
        counts = sorted((c for c in Counter(nums).values() if c >= min_q), reverse=True)
        qty = sorted(quantity, reverse=True)
        if not counts or sum(counts) < sum(qty) or counts[0] < qty[0]:
            return False

        m = len(qty)
        k = len(counts)

        def dfs(idx: int) -> bool:
            if idx == m:
                return True
            need = qty[idx]
            seen: set[int] = set()
            for i in range(k):
                c = counts[i]
                if c >= need and c not in seen:
                    seen.add(c)
                    counts[i] = c - need
                    if dfs(idx + 1):
                        return True
                    counts[i] = c
            return False

        return dfs(0)
