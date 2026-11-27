class Solution {
    public int[] segregateThreeWay(int[] nums) {
        int negCnt = 0, zeroCnt = 0;
        for (int x : nums) {
            if (x < 0) negCnt++;
            else if (x == 0) zeroCnt++;
        }
        int[] res = new int[nums.length];
        int pNeg = 0, pZero = negCnt, pPos = negCnt + zeroCnt;
        for (int x : nums) {
            if (x < 0) res[pNeg++] = x;
            else if (x == 0) res[pZero++] = x;
            else res[pPos++] = x;
        }
        return res;
    }
}
