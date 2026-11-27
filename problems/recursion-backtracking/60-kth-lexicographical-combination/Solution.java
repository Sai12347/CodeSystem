class Solution {
    public String kthCombination(String characters, int combLength, int k) {
        int n = characters.length();
        long[][] comb = new long[n + 1][combLength + 1];
        for (int i = 0; i <= n; i++) {
            comb[i][0] = 1;
            for (int j = 1; j <= Math.min(i, combLength); j++) {
                comb[i][j] = comb[i - 1][j - 1] + comb[i - 1][j];
            }
        }
        StringBuilder sb = new StringBuilder(combLength);
        int start = 0;
        int rem = combLength;
        long kk = k;
        while (rem > 0) {
            for (int i = start; i <= n - rem; i++) {
                long cnt = comb[n - 1 - i][rem - 1];
                if (kk <= cnt) {
                    sb.append(characters.charAt(i));
                    start = i + 1;
                    rem--;
                    break;
                }
                kk -= cnt;
            }
        }
        return sb.toString();
    }
}
