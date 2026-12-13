class Solution {
    public int[] successfulPairs(int[] spells, int[] potions, long success) {
        int m = potions.length;
        int[] sorted = Arrays.copyOf(potions, m);
        Arrays.sort(sorted);
        int[] ans = new int[spells.length];
        for (int i = 0; i < spells.length; i++) {
            long s = spells[i];
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (s * sorted[mid] >= success) {
                    hi = mid;
                } else {
                    lo = mid + 1;
                }
            }
            ans[i] = m - lo;
        }
        return ans;
    }
}
