class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        rank = {v: i for i, v in enumerate(arr2)}
        return sorted(arr1, key=lambda x: (0, rank[x]) if x in rank else (1, x))
