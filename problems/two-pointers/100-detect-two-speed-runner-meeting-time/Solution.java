class Solution {
    public int earliestMeetingTick(int[] nextIdx, int start1, int start2) {
        int n = nextIdx.length;
        int p = start1;
        int q = start2;
        for (int t = 0; t < n; t++) {
            if (p == q) {
                return t;
            }
            p = nextIdx[p];
            q = nextIdx[nextIdx[q]];
        }
        return -1;
    }
}
