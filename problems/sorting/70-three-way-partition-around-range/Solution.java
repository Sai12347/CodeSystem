class Solution {
    public int[] threeWayPartition(int[] nums, int low, int high) {
        int n = nums.length;
        int cLt = 0, cMid = 0;
        for (int x : nums) {
            if (x < low) {
                cLt++;
            } else if (x <= high) {
                cMid++;
            }
        }
        int[] res = new int[n];
        int p0 = 0, p1 = cLt, p2 = cLt + cMid;
        for (int x : nums) {
            if (x < low) {
                res[p0++] = x;
            } else if (x <= high) {
                res[p1++] = x;
            } else {
                res[p2++] = x;
            }
        }
        return res;
    }
}
