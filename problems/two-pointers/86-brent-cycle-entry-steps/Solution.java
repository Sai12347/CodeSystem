class Solution {
    public int stepsUntilFirstRepeat(int[] nextIdx, int start) {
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
        int lam = 1;
        int curr = nextIdx[p1];
        while (curr != p1) {
            curr = nextIdx[curr];
            lam++;
        }
        return mu + lam;
    }
}
