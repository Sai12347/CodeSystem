class Solution {
    public int[] sortArrayByParityII(int[] nums) {
        int[] res = new int[nums.length];
        int evenIdx = 0, oddIdx = 1;
        for (int x : nums) {
            if ((x & 1) == 0) {
                res[evenIdx] = x;
                evenIdx += 2;
            } else {
                res[oddIdx] = x;
                oddIdx += 2;
            }
        }
        return res;
    }
}
