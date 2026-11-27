class Solution {
    public int removeCoveredIntervals(int[][] intervals) {
        int n = intervals.length;
        int[][] arr = new int[n][];
        for (int i = 0; i < n; i++) arr[i] = intervals[i];
        Arrays.sort(arr, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int remaining = 0;
        int maxR = -1;
        for (int[] iv : arr) {
            if (iv[1] > maxR) {
                remaining++;
                maxR = iv[1];
            }
        }
        return remaining;
    }
}
