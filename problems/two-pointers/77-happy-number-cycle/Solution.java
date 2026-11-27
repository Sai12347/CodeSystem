class Solution {
    public boolean isHappy(int n) {
        int slow = n;
        int fast = nextVal(n);
        while (fast != 1 && slow != fast) {
            slow = nextVal(slow);
            fast = nextVal(nextVal(fast));
        }
        return fast == 1;
    }

    private int nextVal(int x) {
        int total = 0;
        while (x > 0) {
            int d = x % 10;
            total += d * d;
            x /= 10;
        }
        return total;
    }
}
