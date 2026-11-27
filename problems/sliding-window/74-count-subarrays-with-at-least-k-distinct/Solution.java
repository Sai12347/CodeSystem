class Solution {
    public long countAtLeastKDistinct(int[] nums, int k) {
        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            freq.merge(nums[right], 1, Integer::sum);
            while (freq.size() >= k) {
                ans += n - right;
                int lx = nums[left++];
                int c = freq.get(lx) - 1;
                if (c == 0) {
                    freq.remove(lx);
                } else {
                    freq.put(lx, c);
                }
            }
        }
        return ans;
    }
}
