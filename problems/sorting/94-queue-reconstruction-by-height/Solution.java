class Solution {
    public int[][] reconstructQueue(int[][] people) {
        int n = people.length;
        int[][] arr = new int[n][];
        for (int i = 0; i < n; i++) arr[i] = people[i];
        Arrays.sort(arr, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int[] bit = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            bit[i] += 1;
            int j = i + (i & -i);
            if (j <= n) bit[j] += bit[i];
        }
        int maxBit = Integer.highestOneBit(n);
        int[][] res = new int[n][];
        for (int[] p : arr) {
            int target = p[1] + 1;
            int idx = 0;
            for (int step = maxBit; step > 0; step >>= 1) {
                int nxt = idx + step;
                if (nxt <= n && bit[nxt] < target) {
                    target -= bit[nxt];
                    idx = nxt;
                }
            }
            res[idx] = p;
            for (int u = idx + 1; u <= n; u += u & -u) {
                bit[u]--;
            }
        }
        return res;
    }
}
