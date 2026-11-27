class Solution {
    public String[] generateBinaryNumbers(int n) {
        String[] res = new String[n];
        Deque<String> q = new ArrayDeque<>();
        q.addLast("1");
        for (int i = 0; i < n; i++) {
            String cur = q.pollFirst();
            res[i] = cur;
            q.addLast(cur + "0");
            q.addLast(cur + "1");
        }
        return res;
    }
}
