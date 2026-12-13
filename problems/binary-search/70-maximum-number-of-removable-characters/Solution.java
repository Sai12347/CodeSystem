class Solution {
    public int maximumRemovals(String s, String p, int[] removable) {
        int n = s.length(), m = p.length(), r = removable.length;
        int[] rank = new int[n];
        Arrays.fill(rank, r + 1);
        for (int i = 0; i < r; i++) {
            rank[removable[i]] = i;
        }
        int lo = 0, hi = r;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            int j = 0;
            for (int i = 0; i < n && j < m; i++) {
                if (rank[i] >= mid && s.charAt(i) == p.charAt(j)) {
                    j++;
                }
            }
            if (j == m) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;
    }
}
