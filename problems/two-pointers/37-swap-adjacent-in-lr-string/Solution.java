class Solution {
    public boolean canTransform(String start, String result) {
        int n = start.length();
        int i = 0, j = 0;
        while (i < n || j < n) {
            while (i < n && start.charAt(i) == 'X') i++;
            while (j < n && result.charAt(j) == 'X') j++;
            if (i == n || j == n) {
                return i == n && j == n;
            }
            char c = start.charAt(i);
            if (c != result.charAt(j)) return false;
            if (c == 'L' && i < j) return false;
            if (c == 'R' && i > j) return false;
            i++;
            j++;
        }
        return true;
    }
}
