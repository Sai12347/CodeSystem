class Solution:
    def minSwapsThreeColors(self, nums: List[int]) -> int:
        target = tuple(sorted(nums))
        start = tuple(nums)
        if start == target:
            return 0
        n = len(nums)
        if n <= 9:
            q = deque([(start, 0)])
            seen = {start}
            while q:
                cur, dist = q.popleft()
                for i in range(n):
                    for j in range(i + 1, n):
                        if cur[i] != cur[j]:
                            nxt = list(cur)
                            nxt[i], nxt[j] = nxt[j], nxt[i]
                            t = tuple(nxt)
                            if t == target:
                                return dist + 1
                            if t not in seen:
                                seen.add(t)
                                q.append((t, dist + 1))
        arr = list(nums)
        c0 = arr.count(0)
        c1 = arr.count(1)
        pos = [[[] for _ in range(3)] for _ in range(3)]
        for i, v in enumerate(arr):
            reg = 0 if i < c0 else (1 if i < c0 + c1 else 2)
            if reg != v:
                pos[reg][v].append(i)
        swaps = 0
        for a, b in ((0, 1), (0, 2), (1, 2)):
            while pos[a][b] and pos[b][a]:
                i = pos[a][b].pop()
                j = pos[b][a].pop()
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
        while pos[0][1] or pos[0][2]:
            if pos[0][1]:
                i, j, k = pos[0][1].pop(), pos[1][2].pop(), pos[2][0].pop()
            else:
                i, j, k = pos[0][2].pop(), pos[2][1].pop(), pos[1][0].pop()
            arr[i], arr[j] = arr[j], arr[i]
            arr[i], arr[k] = arr[k], arr[i]
            swaps += 2
        assert tuple(arr) == target
        return swaps
