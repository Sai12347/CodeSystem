class Solution {
    public List<String> readBinaryWatch(int turnedOn) {
        List<String> res = new ArrayList<>();
        if (turnedOn > 8) {
            return res;
        }
        int[] leds = {8, 4, 2, 1, 32, 16, 8, 4, 2, 1};
        dfs(0, turnedOn, 0, 0, leds, res);
        return res;
    }
    private void dfs(int idx, int rem, int h, int m, int[] leds, List<String> res) {
        if (h >= 12 || m >= 60) {
            return;
        }
        if (rem == 0) {
            res.add(m < 10 ? h + ":0" + m : h + ":" + m);
            return;
        }
        if (10 - idx < rem) {
            return;
        }
        if (idx < 4) {
            dfs(idx + 1, rem - 1, h + leds[idx], m, leds, res);
        } else {
            dfs(idx + 1, rem - 1, h, m + leds[idx], leds, res);
        }
        dfs(idx + 1, rem, h, m, leds, res);
    }
}
