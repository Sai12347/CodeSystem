class Solution {
    public long countEqualABC(String s) {
        Map<Long, Integer> cnt = new HashMap<>();
        cnt.put(0L, 1);
        int a = 0, b = 0, c = 0;
        long ans = 0;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (ch == 'a') {
                a++;
            } else if (ch == 'b') {
                b++;
            } else {
                c++;
            }
            long key = (((long) (a - b)) << 32) | ((long) (a - c) & 0xFFFFFFFFL);
            int cur = cnt.getOrDefault(key, 0);
            ans += cur;
            cnt.put(key, cur + 1);
        }
        return ans;
    }
}
