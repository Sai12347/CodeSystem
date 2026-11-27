class Solution {
    public int maxProfitAssignment(int[] difficulty, int[] profit, int[] worker) {
        int n = difficulty.length;
        int[][] jobs = new int[n][2];
        for (int i = 0; i < n; i++) {
            jobs[i][0] = difficulty[i];
            jobs[i][1] = profit[i];
        }
        Arrays.sort(jobs, (a, b) -> Integer.compare(a[0], b[0]));
        Arrays.sort(worker);
        int total = 0, best = 0, j = 0;
        for (int w : worker) {
            while (j < n && jobs[j][0] <= w) {
                if (jobs[j][1] > best) best = jobs[j][1];
                j++;
            }
            total += best;
        }
        return total;
    }
}
