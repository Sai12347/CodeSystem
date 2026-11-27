class Solution:
    def circularArrayLoop(self, nums: List[int]) -> bool:
        n = len(nums)
        def next_pos(i):
            return (i + nums[i]) % n

        for i in range(n):
            if nums[i] == 0:
                continue
            slow = i
            fast = next_pos(i)
            while nums[fast] * nums[i] > 0 and nums[next_pos(fast)] * nums[i] > 0:
                if slow == fast:
                    if slow == next_pos(slow):
                        break
                    return True
                slow = next_pos(slow)
                fast = next_pos(next_pos(fast))
            curr = i
            val = nums[i]
            while nums[curr] * val > 0:
                nxt = next_pos(curr)
                nums[curr] = 0
                curr = nxt
        return False
