class Solution {
    public boolean isCovered(int[][] ranges, int left, int right) {
        int[] diff = new int[1002];
        for (int[] r : ranges) {
            diff[r[0]]++;
            diff[r[1] + 1]--;
        }
        int cur = 0;
        for (int x = 1; x <= right; x++) {
            cur += diff[x];
            if (x >= left && cur <= 0) {
                return false;
            }
        }
        return true;
    }
}
