class Solution {
    public String kthLargestNumber(String[] nums, int k) {
        String[] arr = Arrays.copyOf(nums, nums.length);
        int target = k - 1;
        int lo = 0, hi = arr.length - 1;
        Random rng = new Random(42);
        while (lo <= hi) {
            String pivot = arr[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                int c = cmpNum(arr[i], pivot);
                if (c > 0) {
                    String t = arr[lt]; arr[lt] = arr[i]; arr[i] = t;
                    lt++; i++;
                } else if (c < 0) {
                    String t = arr[i]; arr[i] = arr[gt]; arr[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else return pivot;
        }
        return arr[target];
    }

    private int cmpNum(String a, String b) {
        if (a.length() != b.length()) return Integer.compare(a.length(), b.length());
        return a.compareTo(b);
    }
}
