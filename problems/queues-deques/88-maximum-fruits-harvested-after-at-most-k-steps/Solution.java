class Solution {
    public int maxTotalFruits(int[][] fruits, int startPos, int k) {
        int left = 0;
        int curSum = 0;
        int maxFruits = 0;
        int n = fruits.length;
        for (int right = 0; right < n; right++) {
            curSum += fruits[right][1];
            while (left <= right) {
                int lPos = fruits[left][0];
                int rPos = fruits[right][0];
                int cost = (rPos - lPos) + Math.min(Math.abs(startPos - lPos), Math.abs(startPos - rPos));
                if (cost <= k) break;
                curSum -= fruits[left][1];
                left++;
            }
            maxFruits = Math.max(maxFruits, curSum);
        }
        return maxFruits;
    }
}
