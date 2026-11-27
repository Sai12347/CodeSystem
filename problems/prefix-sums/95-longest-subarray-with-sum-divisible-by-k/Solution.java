class Solution {
    public int longestSubarrayDivByK(int[] nums, int k) {
        int[] first = new int[k];
        Arrays.fill(first, -2);
        first[0] = -1;
        int rem = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            rem = (int) (((rem + (long) nums[i]) % k + k) % k);
            if (first[rem] != -2) {
                int len = i - first[rem];
                if (len > ans) {
                    ans = len;
                }
            } else {
                first[rem] = i;
            }
        }
        return ans;
    }
}
