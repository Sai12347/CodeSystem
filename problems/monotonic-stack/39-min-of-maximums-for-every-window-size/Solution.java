class Solution {
    public int[] minOfMaximums(int[] nums) {
        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, Integer.MAX_VALUE);
        int[] st = new int[n + 1];
        int top = 0;
        for (int i = 0; i <= n; i++) {
            while (top > 0 && (i == n || nums[st[top - 1]] <= nums[i])) {
                int mid = st[--top];
                int l = top > 0 ? st[top - 1] : -1;
                int span = i - l - 1;
                if (nums[mid] < res[span - 1]) {
                    res[span - 1] = nums[mid];
                }
            }
            st[top++] = i;
        }
        for (int k = n - 2; k >= 0; k--) {
            if (res[k + 1] < res[k]) {
                res[k] = res[k + 1];
            }
        }
        return res;
    }
}
