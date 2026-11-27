class Solution {
    public int punishmentNumber(int n) {
        int total = 0;
        for (int i = 1; i <= n; i++) {
            int r = i % 9;
            if ((r == 0 || r == 1) && canPartition(i * i, i)) {
                total += i * i;
            }
        }
        return total;
    }
    private boolean canPartition(int sq, int target) {
        if (sq < target || target < 0) {
            return false;
        }
        if (sq == target) {
            return true;
        }
        for (int p = 10; p <= sq; p *= 10) {
            int rem = sq % p;
            if (rem <= target && canPartition(sq / p, target - rem)) {
                return true;
            }
        }
        return false;
    }
}
