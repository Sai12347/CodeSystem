class Solution {
    public int numberOfPoints(int[][] nums) {
        int[] diff = new int[1002];
        for (int[] car : nums) {
            diff[car[0]]++;
            diff[car[1] + 1]--;
        }
        int cur = 0, ans = 0;
        for (int i = 1; i <= 1000; i++) {
            cur += diff[i];
            if (cur > 0) {
                ans++;
            }
        }
        return ans;
    }
}
