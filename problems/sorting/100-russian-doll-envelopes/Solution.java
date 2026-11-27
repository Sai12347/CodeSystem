class Solution {
    public int maxEnvelopes(int[][] envelopes) {
        int n = envelopes.length;
        int[][] arr = new int[n][];
        for (int i = 0; i < n; i++) arr[i] = envelopes[i];
        Arrays.sort(arr, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int[] tails = new int[n];
        int size = 0;
        for (int[] e : arr) {
            int h = e[1];
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (tails[mid] < h) lo = mid + 1;
                else hi = mid;
            }
            tails[lo] = h;
            if (lo == size) size++;
        }
        return size;
    }
}
