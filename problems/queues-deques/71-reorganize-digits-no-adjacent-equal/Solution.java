class Solution {
    public boolean canReorganizeDigits(int[] digits) {
        int[] count = new int[10];
        int maxF = 0;
        for (int d : digits) {
            count[d]++;
            maxF = Math.max(maxF, count[d]);
        }
        return maxF <= (digits.length + 1) / 2;
    }
}
