class Solution {
    public long countSubarrays(int[] nums, int k) {
        int mx = nums[0];
        for (int v : nums) {
            if (v > mx) {
                mx = v;
            }
        }
        int left = 0;
        int cnt = 0;
        long ans = 0;
        for (int val : nums) {
            if (val == mx) {
                cnt++;
            }
            while (cnt >= k) {
                if (nums[left] == mx) {
                    cnt--;
                }
                left++;
            }
            ans += left;
        }
        return ans;
    }
}
