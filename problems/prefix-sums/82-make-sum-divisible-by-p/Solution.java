class Solution {
    public int minSubarray(int[] nums, int p) {
        long total = 0;
        for (int x : nums) {
            total += x;
        }
        int rem = (int) (total % p);
        if (rem == 0) {
            return 0;
        }
        int n = nums.length;
        Map<Integer, Integer> last = new HashMap<>();
        last.put(0, -1);
        int cur = 0;
        int ans = n;
        for (int i = 0; i < n; i++) {
            cur = (int) ((cur + (long) nums[i]) % p);
            int need = (cur - rem + p) % p;
            Integer prev = last.get(need);
            if (prev != null) {
                int len = i - prev;
                if (len < ans) {
                    ans = len;
                }
            }
            last.put(cur, i);
        }
        return ans < n ? ans : -1;
    }
}
