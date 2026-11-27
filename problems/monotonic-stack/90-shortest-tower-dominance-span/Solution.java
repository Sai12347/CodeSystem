class Solution {
    public int[] shortestDominanceSpan(int[] heights) {
        int n = heights.length;
        int[] left = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            left[i] = top > 0 ? st[top - 1] : -1;
            st[top++] = i;
        }
        int[] res = new int[n];
        top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            int right = top > 0 ? st[top - 1] : n;
            res[i] = right - left[i] - 1;
            st[top++] = i;
        }
        return res;
    }
}
