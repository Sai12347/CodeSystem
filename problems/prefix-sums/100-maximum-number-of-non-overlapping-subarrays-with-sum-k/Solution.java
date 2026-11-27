class Solution {
    public int maxNonOverlapping(int[] nums, int target) {
        Map<Long, Integer> last = new HashMap<>();
        last.put(0L, -1);
        int lastCut = -1;
        long pref = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            pref += nums[i];
            Integer prev = last.get(pref - target);
            if (prev != null && prev >= lastCut) {
                ans++;
                lastCut = i;
            }
            last.put(pref, i);
        }
        return ans;
    }
}
