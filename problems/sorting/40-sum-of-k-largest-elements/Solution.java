class Solution {
    public long sumKLargest(int[] nums, int k) {
        int n = nums.length;
        if (k == 0) return 0L;
        if (k == n) {
            long total = 0L;
            for (int x : nums) total += x;
            return total;
        }
        int[] arr = Arrays.copyOf(nums, n);
        int target = n - k;
        int lo = 0, hi = n - 1;
        Random rng = new Random(42);
        while (lo <= hi) {
            int pivot = arr[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (arr[i] < pivot) {
                    int t = arr[lt]; arr[lt] = arr[i]; arr[i] = t;
                    lt++; i++;
                } else if (arr[i] > pivot) {
                    int t = arr[i]; arr[i] = arr[gt]; arr[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else break;
        }
        long sum = 0L;
        for (int i = target; i < n; i++) sum += arr[i];
        return sum;
    }
}
