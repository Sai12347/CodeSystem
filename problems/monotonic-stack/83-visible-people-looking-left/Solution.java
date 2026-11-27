class Solution {
    public int[] canSeePersonsLeft(int[] heights) {
        int n = heights.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            int cnt = 0;
            while (top > 0 && st[top - 1] < h) {
                top--;
                cnt++;
            }
            if (top > 0) {
                cnt++;
            }
            res[i] = cnt;
            st[top++] = h;
        }
        return res;
    }
}
