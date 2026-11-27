class Solution {
    public long countEqualEvensOdds(int[] nums) {
        Map<Integer, Integer> cnt = new HashMap<>();
        cnt.put(0, 1);
        int bal = 0;
        long ans = 0;
        for (int x : nums) {
            bal += ((x & 1) == 0) ? 1 : -1;
            int c = cnt.getOrDefault(bal, 0);
            ans += c;
            cnt.put(bal, c + 1);
        }
        return ans;
    }
}
