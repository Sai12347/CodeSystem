class Solution {
    public int[] sortEvenOdd(int[] nums) {
        int n = nums.length;
        int evenLen = (n + 1) / 2;
        int oddLen = n / 2;
        int[] evens = new int[evenLen];
        int[] odds = new int[oddLen];
        for (int i = 0; i < n; i++) {
            if ((i & 1) == 0) evens[i / 2] = nums[i];
            else odds[i / 2] = nums[i];
        }
        Arrays.sort(evens);
        Arrays.sort(odds);
        int[] res = new int[n];
        for (int i = 0; i < evenLen; i++) res[2 * i] = evens[i];
        for (int i = 0; i < oddLen; i++) res[2 * i + 1] = odds[oddLen - 1 - i];
        return res;
    }
}
