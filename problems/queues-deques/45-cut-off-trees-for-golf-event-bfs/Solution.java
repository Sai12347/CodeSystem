class Solution {
    public int cutOffTree(List<List<Integer>> forest) {
        int m = forest.size(), n = forest.get(0).size();
        List<int[]> trees = new ArrayList<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int h = forest.get(r).get(c);
                if (h > 1) trees.add(new int[]{h, r, c});
            }
        }
        trees.sort(Comparator.comparingInt(a -> a[0]));
        int total = 0, cr = 0, cc = 0;
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        for (int[] t : trees) {
            int tr = t[1], tc = t[2];
            int steps = -1;
            if (cr == tr && cc == tc) {
                steps = 0;
            } else {
                Queue<int[]> q = new ArrayDeque<>();
                boolean[][] seen = new boolean[m][n];
                q.offer(new int[]{cr, cc, 0});
                seen[cr][cc] = true;
                while (!q.isEmpty()) {
                    int[] cur = q.poll();
                    int r = cur[0], c = cur[1], d = cur[2];
                    if (r == tr && c == tc) {
                        steps = d;
                        break;
                    }
                    for (int[] dir : dirs) {
                        int nr = r + dir[0], nc = c + dir[1];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && !seen[nr][nc] && forest.get(nr).get(nc) != 0) {
                            seen[nr][nc] = true;
                            q.offer(new int[]{nr, nc, d + 1});
                        }
                    }
                }
            }
            if (steps == -1) return -1;
            total += steps;
            cr = tr;
            cc = tc;
        }
        return total;
    }
}
