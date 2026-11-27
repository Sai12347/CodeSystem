class Solution {
    public long countGood(int[] nums, int k) {
        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();
        long pairs = 0;
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int val = nums[right];
            int c = freq.getOrDefault(val, 0);
            pairs += c;
            freq.put(val, c + 1);
            while (pairs >= k) {
                ans += n - right;
                int lv = nums[left++];
                int nc = freq.get(lv) - 1;
                freq.put(lv, nc);
                pairs -= nc;
            }
        }
        return ans;
    }
}
