class Solution {
    public int[] secondGreaterElement(int[] nums) {
        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, -1);
        int[] s1 = new int[n];
        int[] s2 = new int[n];
        int[] tmp = new int[n];
        int t1 = 0, t2 = 0, tt = 0;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (t2 > 0 && nums[s2[t2 - 1]] < x) {
                res[s2[--t2]] = x;
            }
            while (t1 > 0 && nums[s1[t1 - 1]] < x) {
                tmp[tt++] = s1[--t1];
            }
            while (tt > 0) {
                s2[t2++] = tmp[--tt];
            }
            s1[t1++] = i;
        }
        return res;
    }
}
