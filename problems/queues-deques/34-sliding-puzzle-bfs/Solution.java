class Solution {
    public int slidingPuzzle(int[][] board) {
        String target = "123450";
        StringBuilder sb = new StringBuilder();
        for (int[] row : board) {
            for (int v : row) sb.append(v);
        }
        String start = sb.toString();
        if (start.equals(target)) return 0;
        int[][] neighbors = {
            {1, 3}, {0, 2, 4}, {1, 5},
            {0, 4}, {1, 3, 5}, {2, 4}
        };
        Queue<String> q = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        q.offer(start);
        seen.add(start);
        int steps = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                String cur = q.poll();
                if (cur.equals(target)) return steps;
                int zeroIdx = cur.indexOf('0');
                for (int nxtIdx : neighbors[zeroIdx]) {
                    char[] arr = cur.toCharArray();
                    char tmp = arr[zeroIdx];
                    arr[zeroIdx] = arr[nxtIdx];
                    arr[nxtIdx] = tmp;
                    String nxt = new String(arr);
                    if (seen.add(nxt)) {
                        q.offer(nxt);
                    }
                }
            }
            steps++;
        }
        return -1;
    }
}
