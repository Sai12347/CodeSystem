class Solution {
    public int maxTotalFruits(int[][] fruits, int startPos, int k) {
        int l = 0;
        int total = 0;
        int best = 0;
        for (int r = 0; r < fruits.length; r++) {
            total += fruits[r][1];
            while (l <= r && minSteps(fruits[l][0], fruits[r][0], startPos) > k) {
                total -= fruits[l][1];
                l++;
            }
            if (total > best) {
                best = total;
            }
        }
        return best;
    }

    private int minSteps(int pl, int pr, int startPos) {
        return (pr - pl) + Math.min(Math.abs(startPos - pl), Math.abs(startPos - pr));
    }
}
