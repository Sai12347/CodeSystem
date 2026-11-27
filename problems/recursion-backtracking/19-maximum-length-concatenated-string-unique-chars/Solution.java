class Solution {
    public int maxLength(List<String> arr) {
        int[] masks = new int[arr.size()];
        int[] lens = new int[arr.size()];
        int k = 0;
        for (String s : arr) {
            int m = 0;
            boolean ok = true;
            for (int i = 0; i < s.length(); i++) {
                int bit = 1 << (s.charAt(i) - 'a');
                if ((m & bit) != 0) {
                    ok = false;
                    break;
                }
                m |= bit;
            }
            if (ok) {
                masks[k] = m;
                lens[k] = s.length();
                k++;
            }
        }
        int[] suf = new int[k + 1];
        for (int i = k - 1; i >= 0; i--) suf[i] = suf[i + 1] + lens[i];
        int[] best = new int[1];
        dfs(masks, lens, suf, k, 0, 0, 0, best);
        return best[0];
    }

    private void dfs(int[] masks, int[] lens, int[] suf, int k, int idx, int curMask, int curLen, int[] best) {
        if (curLen > best[0]) best[0] = curLen;
        if (idx == k || curLen + suf[idx] <= best[0] || best[0] == 26) return;
        if ((curMask & masks[idx]) == 0) {
            dfs(masks, lens, suf, k, idx + 1, curMask | masks[idx], curLen + lens[idx], best);
        }
        dfs(masks, lens, suf, k, idx + 1, curMask, curLen, best);
    }
}
