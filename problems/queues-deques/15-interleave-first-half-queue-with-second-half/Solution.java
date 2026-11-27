class Solution {
    public int[] interleaveQueue(int[] nums) {
        int n = nums.length / 2;
        int[] res = new int[nums.length];
        int idx = 0;
        for (int i = 0; i < n; i++) {
            res[idx++] = nums[i];
            res[idx++] = nums[i + n];
        }
        return res;
    }
}
