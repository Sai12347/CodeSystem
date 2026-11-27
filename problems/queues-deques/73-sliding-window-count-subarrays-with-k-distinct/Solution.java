class Solution {
    public int subarraysWithKDistinct(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }

    private int atMost(int[] nums, int m) {
        if (m <= 0) return 0;
        Map<Integer, Integer> count = new HashMap<>();
        int left = 0, ans = 0;
        for (int right = 0; right < nums.length; right++) {
            count.put(nums[right], count.getOrDefault(nums[right], 0) + 1);
            while (count.size() > m) {
                int c = count.get(nums[left]);
                if (c == 1) count.remove(nums[left]);
                else count.put(nums[left], c - 1);
                left++;
            }
            ans += right - left + 1;
        }
        return ans;
    }
}
