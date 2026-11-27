class Solution {
    public int[] getStrongest(int[] arr, int k) {
        int n = arr.length;
        int[] s = Arrays.copyOf(arr, n);
        Arrays.sort(s);
        int m = s[(n - 1) / 2];
        int l = 0, r = n - 1;
        int[] res = new int[k];
        for (int idx = 0; idx < k; idx++) {
            if (m - s[l] > s[r] - m) {
                res[idx] = s[l++];
            } else {
                res[idx] = s[r--];
            }
        }
        return res;
    }
}
