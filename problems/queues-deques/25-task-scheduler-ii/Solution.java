class Solution {
    public long taskSchedulerII(int[] tasks, int space) {
        Map<Integer, Long> last = new HashMap<>();
        long day = 0;
        for (int t : tasks) {
            day++;
            if (last.containsKey(t)) {
                day = Math.max(day, last.get(t) + space + 1);
            }
            last.put(t, day);
        }
        return day;
    }
}
