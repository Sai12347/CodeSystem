class Solution {
    public int countDays(int days, int[][] meetings) {
        int[][] intervals = meetings.clone();
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        int covered = 0;
        int curS = intervals[0][0];
        int curE = intervals[0][1];
        for (int i = 1; i < intervals.length; i++) {
            int s = intervals[i][0];
            int e = intervals[i][1];
            if (s <= curE) {
                if (e > curE) {
                    curE = e;
                }
            } else {
                covered += curE - curS + 1;
                curS = s;
                curE = e;
            }
        }
        covered += curE - curS + 1;
        return days - covered;
    }
}
