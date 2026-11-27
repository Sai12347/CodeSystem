class Solution {
    public int arrayNesting(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] == -1) {
                continue;
            }
            int curr = i;
            int len = 0;
            while (nums[curr] != -1) {
                int nxt = nums[curr];
                nums[curr] = -1;
                curr = nxt;
                len++;
            }
            if (len > best) {
                best = len;
            }
        }
        return best;
    }
}
