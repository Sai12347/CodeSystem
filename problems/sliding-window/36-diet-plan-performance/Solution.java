class Solution {
    public int dietPlanPerformance(int[] calories, int k, int lower, int upper) {
        long windowSum = 0;
        for (int i = 0; i < k; i++) {
            windowSum += calories[i];
        }
        int points = 0;
        if (windowSum < lower) points--;
        else if (windowSum > upper) points++;
        for (int i = k; i < calories.length; i++) {
            windowSum += calories[i] - calories[i - k];
            if (windowSum < lower) points--;
            else if (windowSum > upper) points++;
        }
        return points;
    }
}
