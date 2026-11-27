class Solution {
    public int maximumTastiness(int[] price, int k) {
        int[] arr = price.clone();
        Arrays.sort(arr);
        int lo = 0, hi = (arr[arr.length - 1] - arr[0]) / (k - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            int cnt = 1, last = arr[0];
            for (int i = 1; i < arr.length; i++) {
                if (arr[i] - last >= mid) {
                    cnt++;
                    last = arr[i];
                    if (cnt == k) {
                        break;
                    }
                }
            }
            if (cnt >= k) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;
    }
}
