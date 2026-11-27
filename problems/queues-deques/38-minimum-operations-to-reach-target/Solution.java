class Solution {
    public int minOperations(int start, int target) {
        int ops = 0;
        while (target > start) {
            if (target % 2 == 1) {
                target++;
            } else {
                target /= 2;
            }
            ops++;
        }
        return ops + (start - target);
    }
}
