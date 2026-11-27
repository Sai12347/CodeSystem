class Solution {
    public int maxUniqueTaskStreak(int[] tasks) {
        Map<Integer, Integer> seen = new HashMap<>();
        int left = 0, maxLen = 0;
        for (int right = 0; right < tasks.length; right++) {
            int t = tasks[right];
            if (seen.containsKey(t) && seen.get(t) >= left) {
                left = seen.get(t) + 1;
            }
            seen.put(t, right);
            maxLen = Math.max(maxLen, right - left + 1);
        }
        return maxLen;
    }
}
