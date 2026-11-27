class Solution {
    public int longestZeroXorSubarray(int[] nums) {
        Map<Integer, Integer> first = new HashMap<>();
        first.put(0, -1);
        int px = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            px ^= nums[i];
            Integer prev = first.get(px);
            if (prev != null) {
                int len = i - prev;
                if (len > ans) {
                    ans = len;
                }
            } else {
                first.put(px, i);
            }
        }
        return ans;
    }
}
