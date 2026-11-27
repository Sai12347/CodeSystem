class Solution {
    public int maxPower(String s) {
        int n = s.length();
        int best = 0;
        int i = 0;
        while (i < n) {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) {
                j++;
            }
            if (j - i > best) {
                best = j - i;
            }
            i = j;
        }
        return best;
    }
}
