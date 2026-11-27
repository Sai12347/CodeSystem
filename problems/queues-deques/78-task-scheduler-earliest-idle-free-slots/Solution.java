class Solution {
    public boolean canFinishTasksWithoutIdle(char[] tasks, int n) {
        int[] count = new int[26];
        int maxF = 0;
        for (char c : tasks) {
            count[c - 'A']++;
            maxF = Math.max(maxF, count[c - 'A']);
        }
        int maxCount = 0;
        for (int v : count) {
            if (v == maxF) maxCount++;
        }
        int needed = (maxF - 1) * (n + 1) + maxCount;
        return needed <= tasks.length;
    }
}
