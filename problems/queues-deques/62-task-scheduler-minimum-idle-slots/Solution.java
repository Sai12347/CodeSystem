class Solution {
    public int minIdleSlots(char[] tasks, int n) {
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
        int partCount = maxF - 1;
        int partLength = n - (maxCount - 1);
        int emptySlots = partCount * partLength;
        int availableTasks = tasks.length - maxF * maxCount;
        int idles = Math.max(0, emptySlots - availableTasks);
        return idles;
    }
}
