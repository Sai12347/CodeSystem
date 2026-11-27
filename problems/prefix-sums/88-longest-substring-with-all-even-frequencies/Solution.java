class Solution {
    public int longestEvenFreqSubstring(String s) {
        int[] first = new int[1024];
        Arrays.fill(first, -2);
        first[0] = -1;
        int mask = 0;
        int ans = 0;
        for (int i = 0; i < s.length(); i++) {
            mask ^= 1 << (s.charAt(i) - 'a');
            if (first[mask] != -2) {
                int len = i - first[mask];
                if (len > ans) {
                    ans = len;
                }
            } else {
                first[mask] = i;
            }
        }
        return ans;
    }
}
