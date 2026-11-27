class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        n = len(arr)
        suffix_min = [0] * n
        suffix_min[n - 1] = arr[n - 1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = arr[i] if arr[i] < suffix_min[i + 1] else suffix_min[i + 1]
        chunks = 1
        prefix_max = arr[0]
        for i in range(n - 1):
            if arr[i] > prefix_max:
                prefix_max = arr[i]
            if prefix_max <= suffix_min[i + 1]:
                chunks += 1
        return chunks
