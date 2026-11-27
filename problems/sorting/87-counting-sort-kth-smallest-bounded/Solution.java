class Solution {
    public int kthSmallestBounded(int[] nums, int k) {
        int offset = 1000;
        int[] cnt = new int[2001];
        for (int x : nums) {
            cnt[x + offset]++;
        }
        int seen = 0;
        for (int i = 0; i < cnt.length; i++) {
            seen += cnt[i];
            if (seen >= k) {
                return i - offset;
            }
        }
        return 0;
    }
}
