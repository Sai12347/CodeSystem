class Solution {
    public int smallestWindowAllDistinct(String s) {
        boolean[] seen = new boolean[26];
        int target = 0;
        int n = s.length();
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (!seen[idx]) {
                seen[idx] = true;
                target++;
            }
        }
        int[] cnt = new int[26];
        int distinct = 0;
        int left = 0;
        int ans = n;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            if (cnt[idx] == 0) {
                distinct++;
            }
            cnt[idx]++;
            while (distinct == target) {
                if (right - left + 1 < ans) {
                    ans = right - left + 1;
                }
                int lidx = s.charAt(left++) - 'a';
                cnt[lidx]--;
                if (cnt[lidx] == 0) {
                    distinct--;
                }
            }
        }
        return ans;
    }
}
