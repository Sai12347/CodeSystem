class Solution {
    public String firstNonRepeating(String s) {
        int[] count = new int[26];
        Deque<Character> q = new ArrayDeque<>();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            count[c - 'a']++;
            q.addLast(c);
            while (!q.isEmpty() && count[q.peekFirst() - 'a'] > 1) {
                q.pollFirst();
            }
            sb.append(q.isEmpty() ? '#' : q.peekFirst());
        }
        return sb.toString();
    }
}
