class Solution {
    public int[] findBuildings(int[] heights) {
        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] <= h) {
                top--;
            }
            st[top++] = i;
        }
        return Arrays.copyOf(st, top);
    }
}
