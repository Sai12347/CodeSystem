class Solution {
    public int minimumMoves(int[][] grid) {
        List<int[]> zeros = new ArrayList<>();
        List<int[]> extras = new ArrayList<>();
        for (int r = 0; r < 3; r++) {
            for (int c = 0; c < 3; c++) {
                if (grid[r][c] == 0) {
                    zeros.add(new int[]{r, c});
                } else if (grid[r][c] > 1) {
                    for (int k = 0; k < grid[r][c] - 1; k++) {
                        extras.add(new int[]{r, c});
                    }
                }
            }
        }
        if (zeros.isEmpty()) return 0;
        int[] minCost = new int[]{Integer.MAX_VALUE};
        boolean[] used = new boolean[extras.size()];
        permute(zeros, extras, 0, 0, used, minCost);
        return minCost[0];
    }

    private void permute(List<int[]> zeros, List<int[]> extras, int idx, int curCost, boolean[] used, int[] minCost) {
        if (curCost >= minCost[0]) return;
        if (idx == zeros.size()) {
            minCost[0] = Math.min(minCost[0], curCost);
            return;
        }
        int[] z = zeros.get(idx);
        for (int i = 0; i < extras.size(); i++) {
            if (!used[i]) {
                used[i] = true;
                int[] e = extras.get(i);
                int dist = Math.abs(z[0] - e[0]) + Math.abs(z[1] - e[1]);
                permute(zeros, extras, idx + 1, curCost + dist, used, minCost);
                used[i] = false;
            }
        }
    }
}
