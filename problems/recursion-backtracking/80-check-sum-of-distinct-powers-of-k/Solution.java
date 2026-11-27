class Solution {
    public boolean checkPowersOfK(int n, int k) {
        return check(n, k);
    }

    private boolean check(int x, int k) {
        if (x == 0) return true;
        if (x % k > 1) return false;
        return check(x / k, k);
    }
}
