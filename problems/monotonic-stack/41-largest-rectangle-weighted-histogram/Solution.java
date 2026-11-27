class Solution {
    public long largestWeightedRectangle(int[] heights, int[] widths) {
        int n = heights.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + widths[i];
        }
        int[] st = new int[n + 1];
        int top = 0;
        long best = 0L;
        for (int i = 0; i <= n; i++) {
            int cur = i < n ? heights[i] : 0;
            while (top > 0 && heights[st[top - 1]] >= cur) {
                long h = heights[st[--top]];
                int l = top == 0 ? 0 : st[top - 1] + 1;
                long area = h * (pref[i] - pref[l]);
                if (area > best) best = area;
            }
            st[top++] = i;
        }
        return best;
    }
}
