class Solution {
    public int[] reverseFirstK(int[] nums, int k) {
        int[] res = nums.clone();
        int l = 0, r = k - 1;
        while (l < r) {
            int tmp = res[l];
            res[l] = res[r];
            res[r] = tmp;
            l++;
            r--;
        }
        return res;
    }
}
