class Solution {
    public String deduplicateConsecutive(String s) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (i == 0 || ch != s.charAt(i - 1)) {
                sb.append(ch);
            }
        }
        return sb.toString();
    }
}
