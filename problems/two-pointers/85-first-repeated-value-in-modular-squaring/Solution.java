class Solution {
    public int modSquareCycleLength(int x0, int c, int m) {
        int slow = step(x0, c, m);
        int fast = step(step(x0, c, m), c, m);
        while (slow != fast) {
            slow = step(slow, c, m);
            fast = step(step(fast, c, m), c, m);
        }
        int len = 1;
        int curr = step(slow, c, m);
        while (curr != slow) {
            curr = step(curr, c, m);
            len++;
        }
        return len;
    }

    private int step(int x, int c, int m) {
        return (int) (((long) x * x + c) % m);
    }
}
