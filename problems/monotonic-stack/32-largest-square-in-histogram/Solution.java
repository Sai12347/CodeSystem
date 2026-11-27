class Solution {
    public int largestSquareArea(int[] heights) {
        int n = heights.length;
        int[] st = new int[n + 1];
        int top = 0;
        int bestSide = 0;
        for (int i = 0; i <= n; i++) {
            int cur = i < n ? heights[i] : 0;
            while (top > 0 && heights[st[top - 1]] >= cur) {
                int h = heights[st[--top]];
                int w = top == 0 ? i : i - st[top - 1] - 1;
                int side = Math.min(h, w);
                if (side > bestSide) bestSide = side;
            }
            st[top++] = i;
        }
        return bestSide * bestSide;
    }
}
