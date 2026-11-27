class Solution {
    public int largestRectangleMinWidth(int[] heights, int minWidth) {
        int n = heights.length;
        if (n < minWidth) return 0;
        int[] st = new int[n + 1];
        int top = 0;
        int best = 0;
        for (int i = 0; i <= n; i++) {
            int cur = i < n ? heights[i] : 0;
            while (top > 0 && heights[st[top - 1]] >= cur) {
                int h = heights[st[--top]];
                int w = top == 0 ? i : i - st[top - 1] - 1;
                if (w >= minWidth) {
                    int area = h * w;
                    if (area > best) best = area;
                }
            }
            st[top++] = i;
        }
        return best;
    }
}
