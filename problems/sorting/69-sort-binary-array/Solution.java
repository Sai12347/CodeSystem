class Solution {
    public int[] sortBinaryArray(int[] nums) {
        int[] a = Arrays.copyOf(nums, nums.length);
        int lo = 0;
        for (int i = 0; i < a.length; i++) {
            if (a[i] == 0) {
                int tmp = a[lo];
                a[lo] = a[i];
                a[i] = tmp;
                lo++;
            }
        }
        return a;
    }
}
