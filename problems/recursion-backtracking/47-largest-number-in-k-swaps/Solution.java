class Solution {
    public String largestNumberInKSwaps(String s, int k) {
        char[] arr = s.toCharArray();
        String[] best = new String[]{s};
        dfs(arr, 0, k, best);
        return best[0];
    }
    private void dfs(char[] arr, int idx, int rem, String[] best) {
        int n = arr.length;
        if (rem == 0 || idx >= n - 1) {
            return;
        }
        char maxCh = arr[idx];
        for (int j = idx + 1; j < n; j++) {
            if (arr[j] > maxCh) {
                maxCh = arr[j];
            }
        }
        if (maxCh == arr[idx]) {
            dfs(arr, idx + 1, rem, best);
            return;
        }
        for (int j = n - 1; j > idx; j--) {
            if (arr[j] == maxCh) {
                char tmp = arr[idx];
                arr[idx] = arr[j];
                arr[j] = tmp;
                String cand = new String(arr);
                if (cand.compareTo(best[0]) > 0) {
                    best[0] = cand;
                }
                dfs(arr, idx + 1, rem - 1, best);
                arr[j] = arr[idx];
                arr[idx] = tmp;
            }
        }
    }
}
