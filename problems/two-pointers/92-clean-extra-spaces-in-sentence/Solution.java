class Solution {
    public String normalizeSpaces(String s) {
        int n = s.length();
        int i = 0;
        while (i < n && s.charAt(i) == ' ') {
            i++;
        }
        StringBuilder sb = new StringBuilder();
        while (i < n) {
            char ch = s.charAt(i);
            if (ch != ' ') {
                sb.append(ch);
            } else if (sb.length() > 0 && sb.charAt(sb.length() - 1) != ' ') {
                sb.append(' ');
            }
            i++;
        }
        if (sb.length() > 0 && sb.charAt(sb.length() - 1) == ' ') {
            sb.setLength(sb.length() - 1);
        }
        return sb.toString();
    }
}
