class Solution {
    public int maxWidthOfVerticalArea(int[][] points) {
        int n = points.length;
        int[] xs = new int[n];
        for (int i = 0; i < n; i++) xs[i] = points[i][0];
        Arrays.sort(xs);
        int best = 0;
        for (int i = 1; i < n; i++) {
            int gap = xs[i] - xs[i - 1];
            if (gap > best) best = gap;
        }
        return best;
    }
}
