class Solution:
    def totalSteps(self, nums: List[int]) -> int:
        arr = list(nums)
        steps = 0
        while True:
            nxt = [arr[0]]
            for i in range(1, len(arr)):
                if arr[i - 1] <= arr[i]:
                    nxt.append(arr[i])
            if len(nxt) == len(arr):
                return steps
            arr = nxt
            steps += 1
