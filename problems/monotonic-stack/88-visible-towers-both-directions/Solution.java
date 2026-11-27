class Solution {
    public int[] visibleTowers(int[] heights) {
        int n = heights.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] < h) {
                int j = st[--top];
                res[i]++;
                res[j]++;
            }
            if (top > 0) {
                res[i]++;
                res[st[top - 1]]++;
            }
            st[top++] = i;
        }
        return res;
    }
}
