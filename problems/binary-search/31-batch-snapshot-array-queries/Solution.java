class Solution {
    public int[] snapshotQueries(int length, int[][] updates, int[][] queries) {
        Map<Integer, List<Integer>> snaps = new HashMap<>();
        Map<Integer, List<Integer>> vals = new HashMap<>();
        for (int[] u : updates) {
            snaps.computeIfAbsent(u[1], k -> new ArrayList<>()).add(u[0]);
            vals.computeIfAbsent(u[1], k -> new ArrayList<>()).add(u[2]);
        }
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int idx = queries[i][0];
            int qSnap = queries[i][1];
            List<Integer> sList = snaps.get(idx);
            if (sList == null) {
                ans[i] = 0;
                continue;
            }
            int lo = 0, hi = sList.size();
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (sList.get(mid) <= qSnap) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            ans[i] = lo > 0 ? vals.get(idx).get(lo - 1) : 0;
        }
        return ans;
    }
}
