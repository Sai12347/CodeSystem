class Solution:
    def lsdRadixSortPasses(self, nums: List[int], k: int) -> List[int]:
        arr = list(nums)
        n = len(arr)
        buf = [0] * n
        exp = 1
        for _ in range(k):
            cnt = [0] * 10
            for x in arr:
                cnt[(x // exp) % 10] += 1
            for d in range(1, 10):
                cnt[d] += cnt[d - 1]
            for i in range(n - 1, -1, -1):
                d = (arr[i] // exp) % 10
                cnt[d] -= 1
                buf[cnt[d]] = arr[i]
            arr, buf = buf, arr
            exp *= 10
        return arr
