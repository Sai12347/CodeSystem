class Solution {
    public int findMaxValueOfEquation(int[][] points, int k) {
        int n = points.length;
        int[] dqKey = new int[n];
        int[] dqX = new int[n];
        int head = 0, tail = 0;
        int best = Integer.MIN_VALUE;
        for (int[] pt : points) {
            int x = pt[0];
            int y = pt[1];
            while (head < tail && x - dqX[head] > k) {
                head++;
            }
            if (head < tail) {
                int val = y + x + dqKey[head];
                if (val > best) {
                    best = val;
                }
            }
            int key = y - x;
            while (head < tail && dqKey[tail - 1] <= key) {
                tail--;
            }
            dqKey[tail] = key;
            dqX[tail] = x;
            tail++;
        }
        return best;
    }
}
