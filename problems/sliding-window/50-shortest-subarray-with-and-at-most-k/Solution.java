class Solution {
    public int minimumSubarrayLength(int[] nums, int k) {
        int n = nums.length;
        int[] zeroCount = new int[30];
        int best = n + 1;
        int left = 0;
        for (int right = 0; right < n; right++) {
            int x = nums[right];
            for (int b = 0; b < 30; b++) {
                if (((x >> b) & 1) == 0) {
                    zeroCount[b]++;
                }
            }
            while (left <= right && currentAnd(zeroCount) <= k) {
                int cur = right - left + 1;
                if (cur < best) {
                    best = cur;
                }
                int y = nums[left];
                for (int b = 0; b < 30; b++) {
                    if (((y >> b) & 1) == 0) {
                        zeroCount[b]--;
                    }
                }
                left++;
            }
        }
        return best <= n ? best : -1;
    }
    private int currentAnd(int[] zeroCount) {
        int val = 0;
        for (int b = 0; b < 30; b++) {
            if (zeroCount[b] == 0) {
                val |= (1 << b);
            }
        }
        return val;
    }
}
