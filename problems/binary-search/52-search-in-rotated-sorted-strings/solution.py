class Solution:
    def searchRotatedStrings(self, words: List[str], target: str) -> int:
        lo, hi = 0, len(words) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if words[mid] == target:
                return mid
            if words[lo] <= words[mid]:
                if words[lo] <= target < words[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if words[mid] < target <= words[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1
