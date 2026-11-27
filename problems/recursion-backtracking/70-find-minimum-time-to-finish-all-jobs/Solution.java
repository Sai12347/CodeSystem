class Solution {
    public int minimumTimeRequired(int[] jobs, int k) {
        int n = jobs.length;
        int[] arr = Arrays.copyOf(jobs, n);
        Arrays.sort(arr);
        for (int l = 0, r = n - 1; l < r; l++, r--) {
            int tmp = arr[l];
            arr[l] = arr[r];
            arr[r] = tmp;
        }
        int sum = 0;
        for (int x : arr) {
            sum += x;
        }
        if (k == 1) {
            return sum;
        }
        if (k == n) {
            return arr[0];
        }
        int lo = arr[0], hi = sum;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int[] loads = new int[k];
            if (canFinish(arr, 0, loads, mid)) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
    private boolean canFinish(int[] arr, int idx, int[] loads, int limit) {
        if (idx == arr.length) {
            return true;
        }
        int cur = arr[idx];
        for (int w = 0; w < loads.length; w++) {
            if (loads[w] + cur <= limit) {
                loads[w] += cur;
                if (canFinish(arr, idx + 1, loads, limit)) {
                    return true;
                }
                loads[w] -= cur;
            }
            if (loads[w] == 0 || loads[w] + cur == limit) {
                break;
            }
        }
        return false;
    }
}
