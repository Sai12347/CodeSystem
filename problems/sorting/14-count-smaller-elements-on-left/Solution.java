class Solution {
    public int[] countSmallerLeft(int[] nums) {
        int n = nums.length;
        int[] ans = new int[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(nums, idx, tmp, ans, 0, n - 1);
        return ans;
    }

    private void sort(int[] nums, int[] idx, int[] tmp, int[] ans, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(nums, idx, tmp, ans, l, mid);
        sort(nums, idx, tmp, ans, mid + 1, r);
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            if (nums[idx[i]] < nums[idx[j]]) {
                tmp[k++] = idx[i++];
            } else {
                ans[idx[j]] += (i - l);
                tmp[k++] = idx[j++];
            }
        }
        while (i <= mid) tmp[k++] = idx[i++];
        while (j <= r) {
            ans[idx[j]] += (mid - l + 1);
            tmp[k++] = idx[j++];
        }
        System.arraycopy(tmp, l, idx, l, r - l + 1);
    }
}
