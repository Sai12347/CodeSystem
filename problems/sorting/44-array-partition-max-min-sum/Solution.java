class Solution {
    public int arrayPairSum(int[] nums) {
        int[] s = Arrays.copyOf(nums, nums.length);
        Arrays.sort(s);
        int total = 0;
        for (int i = 0; i < s.length; i += 2) {
            total += s[i];
        }
        return total;
    }
}
