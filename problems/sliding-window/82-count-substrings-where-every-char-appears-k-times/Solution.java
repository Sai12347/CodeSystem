class Solution {
    public long countExactKFreqSubstrings(String s, int k) {
        int n = s.length();
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) {
            arr[i] = s.charAt(i) - 'a';
        }
        long ans = 0;
        for (int d = 1; d <= 26; d++) {
            int w = d * k;
            if (w > n) {
                break;
            }
            int[] cnt = new int[26];
            int exact = 0;
            for (int i = 0; i < n; i++) {
                int c = arr[i];
                if (cnt[c] == k) {
                    exact--;
                }
                cnt[c]++;
                if (cnt[c] == k) {
                    exact++;
                }
                if (i >= w) {
                    int out = arr[i - w];
                    if (cnt[out] == k) {
                        exact--;
                    }
                    cnt[out]--;
                    if (cnt[out] == k) {
                        exact++;
                    }
                }
                if (i >= w - 1 && exact == d) {
                    ans++;
                }
            }
        }
        return ans;
    }
}
