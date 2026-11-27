class Solution {
    public long largestRectangleWithCap(int[] heights, int maxHeight) {
        int n = heights.length;
        int[] st = new int[n + 1];
        int top = 0;
        long best = 0;
        for (int i = 0; i <= n; i++) {
            int cur = (i < n) ? Math.min(heights[i], maxHeight) : 0;
            while (top > 0 && Math.min(heights[st[top - 1]], maxHeight) > cur) {
                int h = Math.min(heights[st[--top]], maxHeight);
                int left = (top > 0) ? st[top - 1] : -1;
                long area = (long) h * (i - left - 1);
                if (area > best) {
                    best = area;
                }
            }
            st[top++] = i;
        }
        return best;
    }
}
