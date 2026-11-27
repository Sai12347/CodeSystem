class Solution {
    public boolean placeWordInCrossword(char[][] board, String word) {
        int m = board.length, n = board[0].length, L = word.length();
        for (int r = 0; r < m; r++) {
            int c = 0;
            while (c < n) {
                if (board[r][c] == '#') { c++; continue; }
                int start = c;
                while (c < n && board[r][c] != '#') c++;
                if (c - start == L && matchRow(board, r, start, word, L)) return true;
            }
        }
        for (int c = 0; c < n; c++) {
            int r = 0;
            while (r < m) {
                if (board[r][c] == '#') { r++; continue; }
                int start = r;
                while (r < m && board[r][c] != '#') r++;
                if (r - start == L && matchCol(board, c, start, word, L)) return true;
            }
        }
        return false;
    }

    private boolean matchRow(char[][] board, int r, int start, String word, int L) {
        boolean fwd = true, bwd = true;
        for (int i = 0; i < L; i++) {
            char ch = board[r][start + i];
            if (ch != ' ') {
                if (ch != word.charAt(i)) fwd = false;
                if (ch != word.charAt(L - 1 - i)) bwd = false;
                if (!fwd && !bwd) return false;
            }
        }
        return true;
    }

    private boolean matchCol(char[][] board, int c, int start, String word, int L) {
        boolean fwd = true, bwd = true;
        for (int i = 0; i < L; i++) {
            char ch = board[start + i][c];
            if (ch != ' ') {
                if (ch != word.charAt(i)) fwd = false;
                if (ch != word.charAt(L - 1 - i)) bwd = false;
                if (!fwd && !bwd) return false;
            }
        }
        return true;
    }
}
