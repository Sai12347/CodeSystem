class Solution {
    public int shortestWithKTargetChars(String s, char target, int k) {
        int n = s.length();
        int left = 0;
        int count = 0;
        int ans = n + 1;
        for (int right = 0; right < n; right++) {
            if (s.charAt(right) == target) {
                count++;
            }
            while (count >= k) {
                if (right - left + 1 < ans) {
                    ans = right - left + 1;
                }
                if (s.charAt(left++) == target) {
                    count--;
                }
            }
        }
        return ans <= n ? ans : -1;
    }
}
