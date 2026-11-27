class Solution {
    public int mctFromLeafValues(int[] arr) {
        int res = 0;
        int[] st = new int[arr.length + 1];
        int top = 0;
        st[top++] = Integer.MAX_VALUE;
        for (int x : arr) {
            while (st[top - 1] <= x) {
                int mid = st[--top];
                res += mid * Math.min(st[top - 1], x);
            }
            st[top++] = x;
        }
        while (top > 2) {
            res += st[--top] * st[top - 1];
        }
        return res;
    }
}
