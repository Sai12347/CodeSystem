class Solution {
    public double findMedian(int[] nums) {
        int n = nums.length;
        int[] a = Arrays.copyOf(nums, n);
        Random rng = new Random(42);
        if (n % 2 == 1) {
            return (double) quickselect(a, n / 2, rng);
        }
        long left = quickselect(a, n / 2 - 1, rng);
        long right = quickselect(a, n / 2, rng);
        return (left + right) / 2.0;
    }

    private int quickselect(int[] a, int k, Random rng) {
        int lo = 0, hi = a.length - 1;
        while (lo <= hi) {
            int pivot = a[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (a[i] < pivot) {
                    int tmp = a[lt]; a[lt] = a[i]; a[i] = tmp;
                    lt++;
                    i++;
                } else if (a[i] > pivot) {
                    int tmp = a[i]; a[i] = a[gt]; a[gt] = tmp;
                    gt--;
                } else {
                    i++;
                }
            }
            if (k < lt) {
                hi = lt - 1;
            } else if (k > gt) {
                lo = gt + 1;
            } else {
                return a[k];
            }
        }
        return a[k];
    }
}
