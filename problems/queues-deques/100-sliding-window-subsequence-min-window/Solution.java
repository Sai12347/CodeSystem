class Solution {
    public int minWindowSubsequenceLength(String s1, String s2) {
        int m = s1.length(), n = s2.length();
        int minLen = Integer.MAX_VALUE;
        int i = 0;
        while (i < m) {
            int j = 0;
            while (i < m && j < n) {
                if (s1.charAt(i) == s2.charAt(j)) {
                    j++;
                }
                i++;
            }
            if (j < n) break;
            int end = i - 1;
            j = n - 1;
            int k = end;
            while (k >= 0 && j >= 0) {
                if (s1.charAt(k) == s2.charAt(j)) {
                    j--;
                }
                k--;
            }
            int start = k + 1;
            minLen = Math.min(minLen, end - start + 1);
            i = start + 1;
        }
        return minLen == Integer.MAX_VALUE ? -1 : minLen;
    }
}
