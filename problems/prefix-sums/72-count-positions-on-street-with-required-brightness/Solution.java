class Solution {
    public int meetRequirement(int n, int[][] lights, int[] requirement) {
        int[] diff = new int[n + 1];
        for (int[] light : lights) {
            int l = Math.max(0, light[0] - light[1]);
            int r = Math.min(n - 1, light[0] + light[1]);
            diff[l]++;
            diff[r + 1]--;
        }
        int bright = 0, ans = 0;
        for (int i = 0; i < n; i++) {
            bright += diff[i];
            if (bright >= requirement[i]) {
                ans++;
            }
        }
        return ans;
    }
}
