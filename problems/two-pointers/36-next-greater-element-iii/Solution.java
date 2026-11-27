class Solution {
    public int nextGreaterElement(int n) {
        char[] digits = Integer.toString(n).toCharArray();
        int i = digits.length - 2;
        while (i >= 0 && digits[i] >= digits[i + 1]) {
            i--;
        }
        if (i < 0) return -1;
        int j = digits.length - 1;
        while (digits[j] <= digits[i]) {
            j--;
        }
        char tmp = digits[i];
        digits[i] = digits[j];
        digits[j] = tmp;
        int left = i + 1, right = digits.length - 1;
        while (left < right) {
            tmp = digits[left];
            digits[left++] = digits[right];
            digits[right--] = tmp;
        }
        long val = Long.parseLong(new String(digits));
        return val <= Integer.MAX_VALUE ? (int) val : -1;
    }
}
