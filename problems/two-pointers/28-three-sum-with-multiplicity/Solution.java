class Solution {
    public int threeSumMulti(int[] arr, int target) {
        final long MOD = 1_000_000_007L;
        Arrays.sort(arr);
        int n = arr.length;
        long ans = 0;
        for (int i = 0; i < n - 2; i++) {
            int rem = target - arr[i];
            int left = i + 1, right = n - 1;
            while (left < right) {
                int s = arr[left] + arr[right];
                if (s < rem) {
                    left++;
                } else if (s > rem) {
                    right--;
                } else if (arr[left] != arr[right]) {
                    long lc = 1;
                    while (left + 1 < right && arr[left] == arr[left + 1]) {
                        lc++;
                        left++;
                    }
                    long rc = 1;
                    while (right - 1 > left && arr[right] == arr[right - 1]) {
                        rc++;
                        right--;
                    }
                    ans = (ans + lc * rc) % MOD;
                    left++;
                    right--;
                } else {
                    long m = right - left + 1;
                    ans = (ans + m * (m - 1) / 2) % MOD;
                    break;
                }
            }
        }
        return (int) ans;
    }
}
