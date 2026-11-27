class Solution {
    public int minTimeToCompleteTasks(int[] tasks, int cooldown) {
        Map<Integer, Integer> lastTime = new HashMap<>();
        int curTime = 0;
        for (int t : tasks) {
            curTime++;
            if (lastTime.containsKey(t)) {
                curTime = Math.max(curTime, lastTime.get(t) + cooldown + 1);
            }
            lastTime.put(t, curTime);
        }
        return curTime;
    }
}
