class Solution {
    public int snakesAndLadders(int[][] board) {
        int n = board.length;
        int target = n * n;
        boolean[] seen = new boolean[target + 1];
        Queue<int[]> q = new ArrayDeque<>();
        q.offer(new int[]{1, 0});
        seen[1] = true;
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int s = cur[0], moves = cur[1];
            if (s == target) return moves;
            for (int roll = 1; roll <= 6 && s + roll <= target; roll++) {
                int nxt = s + roll;
                int r = (nxt - 1) / n;
                int c = (nxt - 1) % n;
                if (r % 2 == 1) c = n - 1 - c;
                int row = n - 1 - r;
                int dest = board[row][c] != -1 ? board[row][c] : nxt;
                if (!seen[dest]) {
                    seen[dest] = true;
                    q.offer(new int[]{dest, moves + 1});
                }
            }
        }
        return -1;
    }
}
