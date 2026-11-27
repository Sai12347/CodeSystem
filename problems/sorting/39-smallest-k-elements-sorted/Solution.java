class Solution {
    public int[] smallestK(int[] nums, int k) {
        int n = nums.length;
        if (k == 0) return new int[0];
        int[] arr = Arrays.copyOf(nums, n);
        if (k < n) {
            int lo = 0, hi = n - 1, target = k - 1;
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
        }
        int[] res = Arrays.copyOf(arr, k);
        Arrays.sort(res);
        return res;
    }
}
