class Solution {
    public int cubeSumCycleLength(int n) {
        int slow = nextCube(n);
        int fast = nextCube(nextCube(n));
        while (slow != fast) {
            slow = nextCube(slow);
            fast = nextCube(nextCube(fast));
        }
        int len = 1;
        int curr = nextCube(slow);
        while (curr != slow) {
            curr = nextCube(curr);
            len++;
        }
        return len;
    }

    private int nextCube(int x) {
        int total = 0;
        while (x > 0) {
            int d = x % 10;
            total += d * d * d;
            x /= 10;
        }
        return total;
    }
}
