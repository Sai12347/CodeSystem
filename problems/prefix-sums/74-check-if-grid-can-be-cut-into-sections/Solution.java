class Solution {
    public boolean checkValidCuts(int n, int[][] rectangles) {
        int m = rectangles.length;
        int[][] xs = new int[m][2];
        int[][] ys = new int[m][2];
        for (int i = 0; i < m; i++) {
            xs[i][0] = rectangles[i][0];
            xs[i][1] = rectangles[i][2];
            ys[i][0] = rectangles[i][1];
            ys[i][1] = rectangles[i][3];
        }
        return canCut(xs) || canCut(ys);
    }

    private boolean canCut(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        int cuts = 0;
        int maxEnd = intervals[0][1];
        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] >= maxEnd) {
                cuts++;
                if (cuts >= 2) {
                    return true;
                }
            }
            if (intervals[i][1] > maxEnd) {
                maxEnd = intervals[i][1];
            }
        }
        return false;
    }
}
