class Solution {
    public long countSubstringsExactKDistinct(String s, int k) {
        return atMost(s, k) - atMost(s, k - 1);
    }
    private long atMost(String s, int limit) {
        if (limit <= 0) {
            return 0L;
        }
        int[] freq = new int[26];
        int distinct = 0;
        int left = 0;
        long total = 0;
        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'a';
            if (freq[idx] == 0) {
                distinct++;
            }
            freq[idx]++;
            while (distinct > limit) {
                int lidx = s.charAt(left++) - 'a';
                freq[lidx]--;
                if (freq[lidx] == 0) {
                    distinct--;
                }
            }
            total += right - left + 1;
        }
        return total;
    }
}
