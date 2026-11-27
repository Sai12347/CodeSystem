class Solution {
    public long[] sumSmallerAfterSelf(int[] nums) {
        int n = nums.length;
        long[] ans = new long[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(nums, idx, tmp, ans, 0, n - 1);
        return ans;
    }

    private void sort(int[] nums, int[] idx, int[] tmp, long[] ans, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(nums, idx, tmp, ans, l, mid);
        sort(nums, idx, tmp, ans, mid + 1, r);
        int j = mid + 1;
        long rightSum = 0L;
        for (int i = l; i <= mid; i++) {
            while (j <= r && nums[idx[j]] < nums[idx[i]]) {
                rightSum += nums[idx[j]];
                j++;
            }
            ans[idx[i]] += rightSum;
        }
        int i = l;
        j = mid + 1;
        int k = l;
        while (i <= mid && j <= r) {
            if (nums[idx[i]] <= nums[idx[j]]) tmp[k++] = idx[i++];
            else tmp[k++] = idx[j++];
        }
        while (i <= mid) tmp[k++] = idx[i++];
        while (j <= r) tmp[k++] = idx[j++];
        System.arraycopy(tmp, l, idx, l, r - l + 1);
    }
}
