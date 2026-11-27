class Solution {
    public int countCompleteSubarrays(int[] nums) {
        int n = nums.length;
        Set<Integer> all = new HashSet<>();
        for (int v : nums) {
            all.add(v);
        }
        int target = all.size();
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int ans = 0;
        for (int right = 0; right < n; right++) {
            freq.put(nums[right], freq.getOrDefault(nums[right], 0) + 1);
            while (freq.size() == target) {
                ans += n - right;
                int lv = nums[left++];
                int c = freq.get(lv) - 1;
                if (c == 0) {
                    freq.remove(lv);
                } else {
                    freq.put(lv, c);
                }
            }
        }
        return ans;
    }
}
