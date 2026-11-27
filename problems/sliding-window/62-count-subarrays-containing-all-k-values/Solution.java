class Solution {
    public long countSubarraysContainingAllK(int[] nums, int k) {
        int n = nums.length;
        if (k > n) {
            return 0L;
        }
        int[] freq = new int[k + 1];
        int covered = 0;
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int val = nums[right];
            if (val >= 1 && val <= k) {
                if (freq[val] == 0) {
                    covered++;
                }
                freq[val]++;
            }
            while (covered == k) {
                ans += n - right;
                int lv = nums[left++];
                if (lv >= 1 && lv <= k) {
                    freq[lv]--;
                    if (freq[lv] == 0) {
                        covered--;
                    }
                }
            }
        }
        return ans;
    }
}
