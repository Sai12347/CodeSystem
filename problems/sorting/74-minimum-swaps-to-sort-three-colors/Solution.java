class Solution {
    public int minSwapsThreeColors(int[] nums) {
        int c0 = 0, c1 = 0;
        for (int v : nums) {
            if (v == 0) c0++;
            else if (v == 1) c1++;
        }
        int[][] m = new int[3][3];
        for (int i = 0; i < nums.length; i++) {
            int region = i < c0 ? 0 : (i < c0 + c1 ? 1 : 2);
            m[region][nums[i]]++;
        }
        int d01 = Math.min(m[0][1], m[1][0]);
        int d02 = Math.min(m[0][2], m[2][0]);
        int d12 = Math.min(m[1][2], m[2][1]);
        int direct = d01 + d02 + d12;
        int misplaced = m[0][1] + m[0][2] + m[1][0] + m[1][2] + m[2][0] + m[2][1];
        int rem = misplaced - 2 * direct;
        return direct + 2 * (rem / 3);
    }
}
