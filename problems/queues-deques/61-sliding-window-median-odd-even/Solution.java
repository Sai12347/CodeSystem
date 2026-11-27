class Solution {
    public double[] medianSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        double[] res = new double[n - k + 1];
        List<Double> win = new ArrayList<>();
        for (int i = 0; i < k; i++) win.add((double) nums[i]);
        Collections.sort(win);
        boolean isOdd = (k % 2 == 1);
        int mid = k / 2;
        for (int i = k; i <= n; i++) {
            if (isOdd) {
                res[i - k] = win.get(mid);
            } else {
                res[i - k] = (win.get(mid - 1) + win.get(mid)) / 2.0;
            }
            if (i < n) {
                double old = (double) nums[i - k];
                int idx = Collections.binarySearch(win, old);
                if (idx < 0) idx = -idx - 1;
                win.remove(idx);
                double incoming = (double) nums[i];
                int ins = Collections.binarySearch(win, incoming);
                if (ins < 0) ins = -ins - 1;
                win.add(ins, incoming);
            }
        }
        return res;
    }
}
