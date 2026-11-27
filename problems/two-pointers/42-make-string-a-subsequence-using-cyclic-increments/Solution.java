class Solution {
    public boolean canMakeSubsequence(String str1, String str2) {
        int i = 0, j = 0;
        int n = str1.length(), m = str2.length();
        while (i < n && j < m) {
            int c1 = str1.charAt(i) - 'a';
            int c2 = str2.charAt(j) - 'a';
            if (c1 == c2 || (c1 + 1) % 26 == c2) {
                j++;
            }
            i++;
        }
        return j == m;
    }
}
