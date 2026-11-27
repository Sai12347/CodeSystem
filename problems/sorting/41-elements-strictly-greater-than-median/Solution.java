class Solution {
    public int[] greaterThanMedian(int[] nums) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int target = (n - 1) / 2;
        int lo = 0, hi = n - 1;
        Random rng = new Random(42);
        int median = arr[0];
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
            else {
                median = pivot;
                break;
            }
        }
        int cnt = 0;
        for (int x : arr) if (x > median) cnt++;
        int[] res = new int[cnt];
        int p = 0;
        for (int x : arr) if (x > median) res[p++] = x;
        Arrays.sort(res);
        return res;
    }
}
