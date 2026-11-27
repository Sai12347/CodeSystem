class Solution {
    public int partitionArray(int[] nums, int k) {
        int[] s = Arrays.copyOf(nums, nums.length);
        Arrays.sort(s);
        int groups = 1;
        int start = s[0];
        for (int x : s) {
            if (x - start > k) {
                groups++;
                start = x;
            }
        }
        return groups;
    }
}
