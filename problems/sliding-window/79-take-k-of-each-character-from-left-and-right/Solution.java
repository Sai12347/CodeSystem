class Solution {
    public int takeCharacters(String s, int k) {
        int n = s.length();
        int[] total = new int[3];
        for (int i = 0; i < n; i++) {
            total[s.charAt(i) - 'a']++;
        }
        if (total[0] < k || total[1] < k || total[2] < k) {
            return -1;
        }
        int[] limits = {total[0] - k, total[1] - k, total[2] - k};
        int[] cur = new int[3];
        int left = 0;
        int bestMid = 0;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            cur[idx]++;
            while (cur[idx] > limits[idx]) {
                cur[s.charAt(left++) - 'a']--;
            }
            if (right - left + 1 > bestMid) {
                bestMid = right - left + 1;
            }
        }
        return n - bestMid;
    }
}
