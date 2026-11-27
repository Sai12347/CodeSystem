class Solution {
    public int shortestWithKDistinct(int[] nums, int k) {
        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int ans = n + 1;
        for (int right = 0; right < n; right++) {
            freq.merge(nums[right], 1, Integer::sum);
            while (freq.size() >= k) {
                if (right - left + 1 < ans) {
                    ans = right - left + 1;
                }
                int lx = nums[left++];
                int c = freq.get(lx) - 1;
                if (c == 0) {
                    freq.remove(lx);
                } else {
                    freq.put(lx, c);
                }
            }
        }
        return ans <= n ? ans : -1;
    }
}
