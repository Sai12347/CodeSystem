class Solution {
    public int maximumPopulation(int[][] logs) {
        int[] diff = new int[101];
        for (int[] log : logs) {
            diff[log[0] - 1950]++;
            diff[log[1] - 1950]--;
        }
        int bestYear = 1950, bestPop = 0, cur = 0;
        for (int i = 0; i <= 100; i++) {
            cur += diff[i];
            if (cur > bestPop) {
                bestPop = cur;
                bestYear = 1950 + i;
            }
        }
        return bestYear;
    }
}
