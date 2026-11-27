class Solution {
    public int minSumOfLengths(int[] arr, int target) {
        int n = arr.length;
        int inf = n + 1;
        int[] bestBefore = new int[n];
        Map<Long, Integer> seen = new HashMap<>();
        seen.put(0L, -1);
        long pref = 0;
        int ans = inf;
        for (int i = 0; i < n; i++) {
            pref += arr[i];
            int curBest = i > 0 ? bestBefore[i - 1] : inf;
            Integer prev = seen.get(pref - target);
            if (prev != null) {
                int len = i - prev;
                if (prev >= 0 && bestBefore[prev] < inf) {
                    int cand = len + bestBefore[prev];
                    if (cand < ans) {
                        ans = cand;
                    }
                }
                if (len < curBest) {
                    curBest = len;
                }
            }
            bestBefore[i] = curBest;
            seen.put(pref, i);
        }
        return ans < inf ? ans : -1;
    }
}
