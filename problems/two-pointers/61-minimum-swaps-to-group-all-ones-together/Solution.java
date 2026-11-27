class Solution {
    public int minSwaps(int[] data) {
        int ones = 0;
        for (int v : data) {
            ones += v;
        }
        if (ones <= 1) {
            return 0;
        }
        int curr = 0;
        int best = 0;
        int left = 0;
        for (int right = 0; right < data.length; right++) {
            curr += data[right];
            if (right - left + 1 > ones) {
                curr -= data[left++];
            }
            if (right - left + 1 == ones && curr > best) {
                best = curr;
            }
        }
        return ones - best;
    }
}
