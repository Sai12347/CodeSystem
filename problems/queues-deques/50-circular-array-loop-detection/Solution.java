class Solution {
    public boolean circularArrayLoop(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            if (nums[i] == 0) continue;
            int slow = i;
            int fast = ((i + nums[i]) % n + n) % n;
            while (nums[fast] * nums[i] > 0 && nums[((fast + nums[fast]) % n + n) % n] * nums[i] > 0) {
                if (slow == fast) {
                    if (slow == ((slow + nums[slow]) % n + n) % n) break;
                    return true;
                }
                slow = ((slow + nums[slow]) % n + n) % n;
                fast = ((fast + nums[fast]) % n + n) % n;
                fast = ((fast + nums[fast]) % n + n) % n;
            }
            int curr = i;
            int val = nums[i];
            while (nums[curr] * val > 0) {
                int nxt = ((curr + nums[curr]) % n + n) % n;
                nums[curr] = 0;
                curr = nxt;
            }
        }
        return false;
    }
}
