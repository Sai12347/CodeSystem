class Solution {
    public int numberOfAlternatingGroups(int[] colors, int k) {
        int n = colors.length;
        int alt = 1;
        int ans = 0;
        for (int i = 1; i < n + k - 1; i++) {
            if (colors[i % n] != colors[(i - 1) % n]) {
                alt++;
            } else {
                alt = 1;
            }
            if (alt >= k) {
                ans++;
            }
        }
        return ans;
    }
}
