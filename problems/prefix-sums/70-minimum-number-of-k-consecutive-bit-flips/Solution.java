class Solution {
    public int minKBitFlips(int[] nums, int k) {
        int n = nums.length;
        int[] diff = new int[n + 1];
        int curFlip = 0, ans = 0;
        for (int i = 0; i < n; i++) {
            curFlip ^= diff[i];
            if ((nums[i] ^ curFlip) == 0) {
                if (i + k > n) {
                    return -1;
                }
                ans++;
                curFlip ^= 1;
                diff[i + k] ^= 1;
            }
        }
        return ans;
    }
}
