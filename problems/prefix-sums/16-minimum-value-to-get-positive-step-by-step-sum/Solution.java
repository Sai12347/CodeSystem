class Solution {
    public int minStartValue(int[] nums) {
        int running = 0;
        int minPref = 0;
        for (int x : nums) {
            running += x;
            if (running < minPref) {
                minPref = running;
            }
        }
        return 1 - minPref;
    }
}
