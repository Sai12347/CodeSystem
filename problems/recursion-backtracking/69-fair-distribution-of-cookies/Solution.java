class Solution {
    public int distributeCookies(int[] cookies, int k) {
        int n = cookies.length;
        int[] bags = Arrays.copyOf(cookies, n);
        Arrays.sort(bags);
        for (int l = 0, r = n - 1; l < r; l++, r--) {
            int tmp = bags[l];
            bags[l] = bags[r];
            bags[r] = tmp;
        }
        if (k == n) {
            return bags[0];
        }
        int total = 0;
        for (int b : bags) {
            total += b;
        }
        int[] loads = new int[k];
        int[] best = new int[]{total};
        dfs(bags, 0, k, loads, best);
        return best[0];
    }
    private void dfs(int[] bags, int idx, int zeroCnt, int[] loads, int[] best) {
        int n = bags.length;
        if (n - idx < zeroCnt) {
            return;
        }
        if (idx == n) {
            int curMax = 0;
            for (int l : loads) {
                if (l > curMax) {
                    curMax = l;
                }
            }
            if (curMax < best[0]) {
                best[0] = curMax;
            }
            return;
        }
        int bag = bags[idx];
        for (int c = 0; c < loads.length; c++) {
            boolean dup = false;
            for (int prev = 0; prev < c; prev++) {
                if (loads[prev] == loads[c]) {
                    dup = true;
                    break;
                }
            }
            if (dup || loads[c] + bag >= best[0]) {
                continue;
            }
            boolean wasZero = loads[c] == 0;
            loads[c] += bag;
            dfs(bags, idx + 1, zeroCnt - (wasZero ? 1 : 0), loads, best);
            loads[c] -= bag;
        }
    }
}
