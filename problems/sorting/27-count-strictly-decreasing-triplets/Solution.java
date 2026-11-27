class Solution {
    public long countDecreasingTriplets(int[] nums) {
        int n = nums.length;
        int[] leftGreater = new int[n];
        int[] rightSmaller = new int[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(nums, idx, tmp, leftGreater, rightSmaller, 0, n - 1);
        long ans = 0L;
        for (int j = 0; j < n; j++) {
            ans += (long) leftGreater[j] * rightSmaller[j];
        }
        return ans;
    }

    private void sort(int[] nums, int[] idx, int[] tmp, int[] lg, int[] rs, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(nums, idx, tmp, lg, rs, l, mid);
        sort(nums, idx, tmp, lg, rs, mid + 1, r);
        int j = mid + 1;
        for (int i = l; i <= mid; i++) {
            while (j <= r && nums[idx[j]] < nums[idx[i]]) j++;
            rs[idx[i]] += (j - (mid + 1));
        }
        int i = l;
        for (j = mid + 1; j <= r; j++) {
            while (i <= mid && nums[idx[i]] <= nums[idx[j]]) i++;
            lg[idx[j]] += (mid - i + 1);
        }
        i = l;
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
