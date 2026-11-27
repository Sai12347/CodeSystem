class Solution {
    public int[] relativeSortArray(int[] arr1, int[] arr2) {
        int[] cnt = new int[1001];
        for (int x : arr1) {
            cnt[x]++;
        }
        int[] res = new int[arr1.length];
        int idx = 0;
        for (int x : arr2) {
            while (cnt[x] > 0) {
                res[idx++] = x;
                cnt[x]--;
            }
        }
        for (int v = 0; v <= 1000; v++) {
            while (cnt[v] > 0) {
                res[idx++] = v;
                cnt[v]--;
            }
        }
        return res;
    }
}
