class Solution {
    public String getHappyString(int n, int k) {
        int block = 1 << (n - 1);
        if (k > 3 * block) return "";
        k--;
        char[] all = {'a', 'b', 'c'};
        StringBuilder sb = new StringBuilder(n);
        char prev = all[k / block];
        sb.append(prev);
        k %= block;
        for (int i = 1; i < n; i++) {
            block >>= 1;
            int pick = k / block;
            k %= block;
            int seen = 0;
            for (char c : all) {
                if (c != prev) {
                    if (seen == pick) {
                        prev = c;
                        sb.append(c);
                        break;
                    }
                    seen++;
                }
            }
        }
        return sb.toString();
    }
}
