class Solution:
    def minMovesToMakePalindrome(self, s: str) -> int:
        a = list(s)
        left = 0
        right = len(a) - 1
        moves = 0
        while left < right:
            k = right
            while k > left and a[k] != a[left]:
                k -= 1
            if k == left:
                a[left], a[left + 1] = a[left + 1], a[left]
                moves += 1
            else:
                while k < right:
                    a[k], a[k + 1] = a[k + 1], a[k]
                    k += 1
                    moves += 1
                left += 1
                right -= 1
        return moves
