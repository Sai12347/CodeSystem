class Solution {
    public int compressedLength(String s) {
        int n = s.length();
        int i = 0;
        int total = 0;
        while (i < n) {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) {
                j++;
            }
            int run = j - i;
            total += 1;
            if (run > 1) {
                while (run > 0) {
                    total++;
                    run /= 10;
                }
            }
            i = j;
        }
        return total;
    }
}
