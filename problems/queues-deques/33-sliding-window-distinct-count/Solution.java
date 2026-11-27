class Solution {
    public int[] countDistinctInWindows(int[] nums, int k) {
        Map<Integer, Integer> map = new HashMap<>();
        int n = nums.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            map.put(nums[i], map.getOrDefault(nums[i], 0) + 1);
            if (i >= k) {
                int old = nums[i - k];
                int c = map.get(old);
                if (c == 1) map.remove(old);
                else map.put(old, c - 1);
            }
            if (i >= k - 1) {
                res[i - k + 1] = map.size();
            }
        }
        return res;
    }
}
