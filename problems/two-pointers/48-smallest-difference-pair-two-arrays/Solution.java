class Solution {
    public int smallestDifference(int[] a, int[] b) {
        Arrays.sort(a);
        Arrays.sort(b);
        int i = 0;
        int j = 0;
        int n = a.length;
        int m = b.length;
        int best = Math.abs(a[0] - b[0]);
        while (i < n && j < m) {
            int diff = Math.abs(a[i] - b[j]);
            if (diff < best) {
                best = diff;
                if (best == 0) {
                    return 0;
                }
            }
            if (a[i] < b[j]) {
                i++;
            } else {
                j++;
            }
        }
        return best;
    }
}
