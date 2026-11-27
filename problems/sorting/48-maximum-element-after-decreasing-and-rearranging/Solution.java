class Solution {
    public int maximumElementAfterDecrementingAndRearranging(int[] arr) {
        int[] s = Arrays.copyOf(arr, arr.length);
        Arrays.sort(s);
        int ans = 0;
        for (int x : s) {
            if (x > ans) {
                ans++;
            }
        }
        return ans;
    }
}
