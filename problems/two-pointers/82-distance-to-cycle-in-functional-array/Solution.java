class Solution {
    public int tailLength(int[] nextIdx, int start) {
        int slow = nextIdx[start];
        int fast = nextIdx[nextIdx[start]];
        while (slow != fast) {
            slow = nextIdx[slow];
            fast = nextIdx[nextIdx[fast]];
        }
        int p1 = start;
        int p2 = slow;
        int mu = 0;
        while (p1 != p2) {
            p1 = nextIdx[p1];
            p2 = nextIdx[p2];
            mu++;
        }
        return mu;
    }
}
