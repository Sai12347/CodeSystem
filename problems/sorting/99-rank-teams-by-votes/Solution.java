class Solution {
    public String rankTeams(String[] votes) {
        int m = votes[0].length();
        int[][] counts = new int[26][m];
        for (String v : votes) {
            for (int pos = 0; pos < m; pos++) {
                counts[v.charAt(pos) - 'A'][pos]++;
            }
        }
        Character[] teams = new Character[m];
        for (int i = 0; i < m; i++) teams[i] = votes[0].charAt(i);
        Arrays.sort(teams, (a, b) -> {
            int ia = a - 'A', ib = b - 'A';
            for (int pos = 0; pos < m; pos++) {
                if (counts[ia][pos] != counts[ib][pos]) {
                    return Integer.compare(counts[ib][pos], counts[ia][pos]);
                }
            }
            return Character.compare(a, b);
        });
        StringBuilder sb = new StringBuilder(m);
        for (char c : teams) sb.append(c);
        return sb.toString();
    }
}
