class Solution {
    public int twoCitySchedCost(int[][] costs) {
        int m = costs.length;
        int[][] arr = new int[m][];
        for (int i = 0; i < m; i++) arr[i] = costs[i];
        Arrays.sort(arr, (x, y) -> Integer.compare(x[0] - x[1], y[0] - y[1]));
        int half = m / 2;
        int total = 0;
        for (int i = 0; i < half; i++) total += arr[i][0];
        for (int i = half; i < m; i++) total += arr[i][1];
        return total;
    }
}
