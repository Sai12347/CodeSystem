class Solution {
    public int[] cartesianTreeParents(int[] nums) {
        int n = nums.length;
        int[] parent = new int[n];
        Arrays.fill(parent, -1);
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            int last = -1;
            while (top > 0 && nums[st[top - 1]] < x) {
                last = st[--top];
            }
            if (top > 0) {
                parent[i] = st[top - 1];
            }
            if (last != -1) {
                parent[last] = i;
            }
            st[top++] = i;
        }
        return parent;
    }
}
