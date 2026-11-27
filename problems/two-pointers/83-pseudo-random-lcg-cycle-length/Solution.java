class Solution {
    public int lcgCycleLength(int a, int c, int m, int x0) {
        int slow = step(x0, a, c, m);
        int fast = step(step(x0, a, c, m), a, c, m);
        while (slow != fast) {
            slow = step(slow, a, c, m);
            fast = step(step(fast, a, c, m), a, c, m);
        }
        int len = 1;
        int curr = step(slow, a, c, m);
        while (curr != slow) {
            curr = step(curr, a, c, m);
            len++;
        }
        return len;
    }

    private int step(int x, int a, int c, int m) {
        return (int) (((long) a * x + c) % m);
    }
}
