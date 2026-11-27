class Solution {
    public int[][] sortTheStudents(int[][] score, int k) {
        int m = score.length;
        int[][] res = new int[m][];
        for (int i = 0; i < m; i++) {
            res[i] = score[i];
        }
        Arrays.sort(res, (a, b) -> Integer.compare(b[k], a[k]));
        return res;
    }
}
