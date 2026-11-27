class Solution {
    public int findCycleEntry(int[] nextIdx, int start) {
        int slow = nextIdx[start];
        int fast = nextIdx[nextIdx[start]];
        while (slow != fast) {
            slow = nextIdx[slow];
            fast = nextIdx[nextIdx[fast]];
        }
        int p1 = start;
        int p2 = slow;
        while (p1 != p2) {
            p1 = nextIdx[p1];
            p2 = nextIdx[p2];
        }
        return p1;
    }
}
