class Solution {
    public int[] sortTransformedArray(int[] nums, int a, int b, int c) {
        int n = nums.length;
        int[] res = new int[n];
        int left = 0;
        int right = n - 1;
        int idx = a >= 0 ? n - 1 : 0;
        while (left <= right) {
            int x1 = nums[left];
            int x2 = nums[right];
            int lv = a * x1 * x1 + b * x1 + c;
            int rv = a * x2 * x2 + b * x2 + c;
            if (a >= 0) {
                if (lv >= rv) {
                    res[idx--] = lv;
                    left++;
                } else {
                    res[idx--] = rv;
                    right--;
                }
            } else {
                if (lv <= rv) {
                    res[idx++] = lv;
                    left++;
                } else {
                    res[idx++] = rv;
                    right--;
                }
            }
        }
        return res;
    }
}
