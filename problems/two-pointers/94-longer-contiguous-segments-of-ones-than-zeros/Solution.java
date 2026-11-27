class Solution {
    public boolean checkZeroOnes(String s) {
        int n = s.length();
        int maxOnes = 0;
        int maxZeros = 0;
        int i = 0;
        while (i < n) {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) {
                j++;
            }
            int run = j - i;
            if (s.charAt(i) == '1') {
                if (run > maxOnes) {
                    maxOnes = run;
                }
            } else {
                if (run > maxZeros) {
                    maxZeros = run;
                }
            }
            i = j;
        }
        return maxOnes > maxZeros;
    }
}
