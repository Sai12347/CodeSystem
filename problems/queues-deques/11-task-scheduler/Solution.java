class Solution {
    public int leastInterval(char[] tasks, int n) {
        int[] freq = new int[26];
        for (char c : tasks) {
            freq[c - 'A']++;
        }
        int maxF = 0;
        for (int f : freq) {
            if (f > maxF) maxF = f;
        }
        int maxCount = 0;
        for (int f : freq) {
            if (f == maxF) maxCount++;
        }
        int partCount = maxF - 1;
        int emptySlots = partCount * (n - (maxCount - 1));
        int availableTasks = tasks.length - maxF * maxCount;
        int idles = Math.max(0, emptySlots - availableTasks);
        return tasks.length + idles;
    }
}
