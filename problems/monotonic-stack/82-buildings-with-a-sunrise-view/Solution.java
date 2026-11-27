class Solution {
    public int[] findSunriseBuildings(int[] heights) {
        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            if (top == 0 || heights[i] > heights[st[top - 1]]) {
                st[top++] = i;
            }
        }
        return Arrays.copyOf(st, top);
    }
}
