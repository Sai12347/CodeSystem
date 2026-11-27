class Solution {
    public int longestSubarrayMinArea(int[] heights, long target) {
        int n = heights.length;
        int[] left = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            left[i] = (top > 0) ? st[top - 1] : -1;
            st[top++] = i;
        }
        int best = 0;
        top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            int right = (top > 0) ? st[top - 1] : n;
            int width = right - left[i] - 1;
            if ((long) h * width >= target && width > best) {
                best = width;
            }
            st[top++] = i;
        }
        return best;
    }
}
