class Solution {
    public int[] advancePermutations(int[] nums, int k) {
        int n = nums.length;
        int[] a = Arrays.copyOf(nums, n);
        if (n <= 1) {
            return a;
        }
        for (int step = 0; step < k; step++) {
            int i = n - 2;
            while (i >= 0 && a[i] >= a[i + 1]) {
                i--;
            }
            if (i >= 0) {
                int j = n - 1;
                while (a[j] <= a[i]) {
                    j--;
                }
                int tmp = a[i];
                a[i] = a[j];
                a[j] = tmp;
            }
            int l = i + 1, r = n - 1;
            while (l < r) {
                int tmp = a[l];
                a[l] = a[r];
                a[r] = tmp;
                l++;
                r--;
            }
        }
        return a;
    }
}
