class Solution {
    public int countWordPaths(char[][] board, String word) {
        int m = board.length, n = board[0].length, L = word.length();
        if (L > m * n) return 0;
        int[] bcnt = new int[128];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) bcnt[board[r][c]]++;
        }
        int[] wcnt = new int[128];
        for (int i = 0; i < L; i++) {
            char ch = word.charAt(i);
            if (++wcnt[ch] > bcnt[ch]) return 0;
        }
        if (L == 1) return bcnt[word.charAt(0)];
        char[] chars = word.toCharArray();
        int ans = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (board[r][c] == chars[0]) {
                    ans += dfs(board, chars, r, c, 0, m, n);
                }
            }
        }
        return ans;
    }

    private int dfs(char[][] board, char[] word, int r, int c, int idx, int m, int n) {
        if (idx == word.length - 1) return 1;
        char saved = board[r][c];
        board[r][c] = '#';
        char nxt = word[idx + 1];
        int total = 0;
        if (r > 0 && board[r - 1][c] == nxt) total += dfs(board, word, r - 1, c, idx + 1, m, n);
        if (r + 1 < m && board[r + 1][c] == nxt) total += dfs(board, word, r + 1, c, idx + 1, m, n);
        if (c > 0 && board[r][c - 1] == nxt) total += dfs(board, word, r, c - 1, idx + 1, m, n);
        if (c + 1 < n && board[r][c + 1] == nxt) total += dfs(board, word, r, c + 1, idx + 1, m, n);
        board[r][c] = saved;
        return total;
    }
}
