class Solution {
    public int longestWPI(int[] hours) {
        Map<Integer, Integer> first = new HashMap<>();
        int pref = 0;
        int ans = 0;
        for (int i = 0; i < hours.length; i++) {
            pref += hours[i] > 8 ? 1 : -1;
            if (pref > 0) {
                ans = i + 1;
            } else {
                Integer prev = first.get(pref - 1);
                if (prev != null && i - prev > ans) {
                    ans = i - prev;
                }
                first.putIfAbsent(pref, i);
            }
        }
        return ans;
    }
}
