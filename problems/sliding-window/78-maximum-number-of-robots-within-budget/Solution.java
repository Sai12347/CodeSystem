class Solution {
    public int maximumRobots(int[] chargeTimes, int[] runningCosts, long budget) {
        int n = chargeTimes.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        int left = 0;
        long runSum = 0;
        int ans = 0;
        for (int right = 0; right < n; right++) {
            while (head < tail && chargeTimes[dq[tail - 1]] <= chargeTimes[right]) {
                tail--;
            }
            dq[tail++] = right;
            runSum += runningCosts[right];
            while (left <= right && (long) chargeTimes[dq[head]] + (long) (right - left + 1) * runSum > budget) {
                runSum -= runningCosts[left];
                if (dq[head] == left) {
                    head++;
                }
                left++;
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;
    }
}
