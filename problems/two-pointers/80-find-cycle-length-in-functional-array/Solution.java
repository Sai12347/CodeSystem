class Solution {
    public int cycleLength(int[] nextIdx, int start) {
        int slow = nextIdx[start];
        int fast = nextIdx[nextIdx[start]];
        while (slow != fast) {
            slow = nextIdx[slow];
            fast = nextIdx[nextIdx[fast]];
        }
        int len = 1;
        int curr = nextIdx[slow];
        while (curr != slow) {
            curr = nextIdx[curr];
            len++;
        }
        return len;
    }
}
