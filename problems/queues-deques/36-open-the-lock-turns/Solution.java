class Solution {
    public int openLock(String[] deadends, String target) {
        Set<String> dead = new HashSet<>(Arrays.asList(deadends));
        if (dead.contains("0000")) return -1;
        if ("0000".equals(target)) return 0;
        Queue<String> q = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        q.offer("0000");
        seen.add("0000");
        int turns = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                String cur = q.poll();
                if (cur.equals(target)) return turns;
                for (int i = 0; i < 4; i++) {
                    char c = cur.charAt(i);
                    char up = (c == '9') ? '0' : (char)(c + 1);
                    char down = (c == '0') ? '9' : (char)(c - 1);
                    String s1 = cur.substring(0, i) + up + cur.substring(i + 1);
                    String s2 = cur.substring(0, i) + down + cur.substring(i + 1);
                    if (!dead.contains(s1) && seen.add(s1)) q.offer(s1);
                    if (!dead.contains(s2) && seen.add(s2)) q.offer(s2);
                }
            }
            turns++;
        }
        return -1;
    }
}
