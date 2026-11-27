class Solution {
    public int minFlipsMonoIncr(String s) {
        int rightZeros = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '0') {
                rightZeros++;
            }
        }
        int leftOnes = 0;
        int ans = rightZeros;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '0') {
                rightZeros--;
            } else {
                leftOnes++;
            }
            if (leftOnes + rightZeros < ans) {
                ans = leftOnes + rightZeros;
            }
        }
        return ans;
    }
}
