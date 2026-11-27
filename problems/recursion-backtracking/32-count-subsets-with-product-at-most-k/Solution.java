class Solution {
    public int countSubsetsProductAtMostK(int[] nums, int k) {
        int ones = 0;
        int[] buf = new int[nums.length];
        int m = 0;
        for (int x : nums) {
            if (x == 1) ones++;
            else if (x <= k) buf[m++] = x;
        }
        int mid = m / 2;
        long[] left = gen(buf, 0, mid, k);
        long[] right = gen(buf, mid, m, k);
        Arrays.sort(left);
        Arrays.sort(right);
        int validOthers = 0;
        int j = right.length - 1;
        for (long a : left) {
            long lim = k / a;
            while (j >= 0 && right[j] > lim) j--;
            if (j < 0) break;
            validOthers += j + 1;
        }
        return validOthers * (1 << ones) - 1;
    }

    private long[] gen(int[] arr, int l, int r, int k) {
        int m = r - l;
        long[] res = new long[1 << m];
        int size = 1;
        res[0] = 1L;
        for (int i = l; i < r; i++) {
            int x = arr[i];
            long lim = k / x;
            int cur = size;
            for (int j = 0; j < cur; j++) {
                if (res[j] <= lim) res[size++] = res[j] * x;
            }
        }
        return Arrays.copyOf(res, size);
    }
}
