class Solution {
    public int countUniqueSorted(int[] nums) {
        if (nums.length == 0) {
            return 0;
        }
        int count = 1;
        int slow = 0;
        for (int fast = 1; fast < nums.length; fast++) {
            if (nums[fast] != nums[slow]) {
                count++;
                slow = fast;
            }
        }
        return count;
    }
}
