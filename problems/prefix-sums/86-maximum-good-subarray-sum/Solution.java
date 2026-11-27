class Solution {
    public long maximumSubarraySum(int[] nums, int k) {
        Map<Long, Long> minPref = new HashMap<>();
        long pref = 0;
        long best = Long.MIN_VALUE;
        boolean found = false;
        for (int num : nums) {
            long x = num;
            long prefAfter = pref + x;
            Long p1 = minPref.get(x - k);
            if (p1 != null) {
                long cand = prefAfter - p1;
                if (!found || cand > best) {
                    best = cand;
                    found = true;
                }
            }
            Long p2 = minPref.get(x + k);
            if (p2 != null) {
                long cand = prefAfter - p2;
                if (!found || cand > best) {
                    best = cand;
                    found = true;
                }
            }
            Long curMin = minPref.get(x);
            if (curMin == null || pref < curMin) {
                minPref.put(x, pref);
            }
            pref = prefAfter;
        }
        return found ? best : 0L;
    }
}
