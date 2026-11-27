class Solution {
    public int findTheDistanceValue(int[] arr1, int[] arr2, int d) {
        Arrays.sort(arr1);
        Arrays.sort(arr2);
        int j = 0, m = arr2.length, ans = 0;
        for (int x : arr1) {
            while (j < m && arr2[j] < x - d) {
                j++;
            }
            if (j == m || arr2[j] > x + d) {
                ans++;
            }
        }
        return ans;
    }
}
