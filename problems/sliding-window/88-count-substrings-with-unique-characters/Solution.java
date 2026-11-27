class Solution {
    public long countUniqueCharSubstrings(String s) {
        int[] last = new int[26];
        Arrays.fill(last, -1);
        int left = 0;
        long ans = 0;
        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'a';
            if (last[idx] >= left) {
                left = last[idx] + 1;
            }
            last[idx] = right;
            ans += right - left + 1;
        }
        return ans;
    }
}
