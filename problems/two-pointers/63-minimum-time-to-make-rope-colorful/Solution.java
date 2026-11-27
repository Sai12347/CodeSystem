class Solution {
    public int minCost(String colors, int[] neededTime) {
        int n = colors.length();
        int total = 0;
        int i = 0;
        while (i < n) {
            int j = i;
            int runSum = 0;
            int runMax = 0;
            char c = colors.charAt(i);
            while (j < n && colors.charAt(j) == c) {
                int t = neededTime[j];
                runSum += t;
                if (t > runMax) {
                    runMax = t;
                }
                j++;
            }
            total += runSum - runMax;
            i = j;
        }
        return total;
    }
}
