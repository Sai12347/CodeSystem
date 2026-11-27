class Solution {
    public int longestEqualLettersDigits(String s) {
        Map<Integer, Integer> first = new HashMap<>();
        first.put(0, -1);
        int bal = 0;
        int ans = 0;
        for (int i = 0; i < s.length(); i++) {
            bal += Character.isLetter(s.charAt(i)) ? 1 : -1;
            Integer prev = first.get(bal);
            if (prev != null) {
                int len = i - prev;
                if (len > ans) {
                    ans = len;
                }
            } else {
                first.put(bal, i);
            }
        }
        return ans;
    }
}
