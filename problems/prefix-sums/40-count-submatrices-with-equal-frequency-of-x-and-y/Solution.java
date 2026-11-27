class Solution {
    public int numberOfSubmatrices(String[] grid) {
        int n = grid[0].length();
        int[] colX = new int[n];
        int[] colY = new int[n];
        int ans = 0;
        for (String row : grid) {
            int rx = 0, ry = 0;
            for (int j = 0; j < n; j++) {
                char ch = row.charAt(j);
                if (ch == 'X') colX[j]++;
                else if (ch == 'Y') colY[j]++;
                rx += colX[j];
                ry += colY[j];
                if (rx > 0 && rx == ry) {
                    ans++;
                }
            }
        }
        return ans;
    }
}
