class Solution {
    public int numOfSubarrays(int[] arr, int k, int threshold) {
        long target = (long) k * threshold;
        long windowSum = 0;
        for (int i = 0; i < k; i++) {
            windowSum += arr[i];
        }
        int count = windowSum >= target ? 1 : 0;
        for (int i = k; i < arr.length; i++) {
            windowSum += arr[i] - arr[i - k];
            if (windowSum >= target) {
                count++;
            }
        }
        return count;
    }
}
