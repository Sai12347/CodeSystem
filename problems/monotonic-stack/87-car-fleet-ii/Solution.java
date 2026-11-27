class Solution {
    public double[] getCollisionTimes(int[][] cars) {
        int n = cars.length;
        double[] res = new double[n];
        Arrays.fill(res, -1.0);
        int[] st = new int[n];
        int top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int pos = cars[i][0];
            int spd = cars[i][1];
            while (top > 0) {
                int j = st[top - 1];
                int posJ = cars[j][0];
                int spdJ = cars[j][1];
                if (spd <= spdJ) {
                    top--;
                } else {
                    double t = (double) (posJ - pos) / (double) (spd - spdJ);
                    if (res[j] > 0.0 && t >= res[j]) {
                        top--;
                    } else {
                        res[i] = t;
                        break;
                    }
                }
            }
            st[top++] = i;
        }
        return res;
    }
}
