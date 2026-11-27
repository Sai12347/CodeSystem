class Solution {
    public int longestAtMostKVowels(String s, int k) {
        int left = 0;
        int vowels = 0;
        int ans = 0;
        for (int right = 0; right < s.length(); right++) {
            char ch = s.charAt(right);
            if (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u') {
                vowels++;
            }
            while (vowels > k) {
                char lch = s.charAt(left++);
                if (lch == 'a' || lch == 'e' || lch == 'i' || lch == 'o' || lch == 'u') {
                    vowels--;
                }
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;
    }
}
