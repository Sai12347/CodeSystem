class Solution {
    public boolean verifyPreorder(int[] preorder) {
        int n = preorder.length;
        int[] st = new int[n];
        int top = 0;
        long low = Long.MIN_VALUE;
        for (int x : preorder) {
            if (x < low) return false;
            while (top > 0 && x > st[top - 1]) {
                low = st[--top];
            }
            st[top++] = x;
        }
        return true;
    }
}
