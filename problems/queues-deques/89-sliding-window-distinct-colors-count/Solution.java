class Solution {
    public int[] distinctColorsInWindows(int[] colors, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        int n = colors.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            freq.put(colors[i], freq.getOrDefault(colors[i], 0) + 1);
            if (i >= k) {
                int old = colors[i - k];
                int count = freq.get(old);
                if (count == 1) freq.remove(old);
                else freq.put(old, count - 1);
            }
            if (i >= k - 1) {
                res[i - k + 1] = freq.size();
            }
        }
        return res;
    }
}
