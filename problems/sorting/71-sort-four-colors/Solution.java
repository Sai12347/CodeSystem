class Solution {
    public int[] sortFourColors(int[] nums) {
        int[] a = Arrays.copyOf(nums, nums.length);
        int p0 = 0, p1 = 0, i = 0, p3 = a.length - 1;
        while (i <= p3) {
            int val = a[i];
            if (val == 3) {
                a[i] = a[p3];
                a[p3] = 3;
                p3--;
            } else if (val == 2) {
                i++;
            } else if (val == 1) {
                int tmp = a[i];
                a[i] = a[p1];
                a[p1] = tmp;
                p1++;
                i++;
            } else {
                int tmp = a[i];
                a[i] = a[p1];
                a[p1] = tmp;
                tmp = a[p1];
                a[p1] = a[p0];
                a[p0] = tmp;
                p0++;
                p1++;
                i++;
            }
        }
        return a;
    }
}
