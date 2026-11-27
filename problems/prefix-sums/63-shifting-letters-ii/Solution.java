class Solution {
    public String shiftingLetters(String s, int[][] shifts) {
        int n = s.length();
        int[] diff = new int[n + 1];
        for (int[] sh : shifts) {
            int delta = sh[2] == 1 ? 1 : -1;
            diff[sh[0]] += delta;
            diff[sh[1] + 1] -= delta;
        }
        char[] out = new char[n];
        int cur = 0;
        for (int i = 0; i < n; i++) {
            cur += diff[i];
            int shifted = ((s.charAt(i) - 'a' + cur) % 26 + 26) % 26;
            out[i] = (char) ('a' + shifted);
        }
        return new String(out);
    }
}
