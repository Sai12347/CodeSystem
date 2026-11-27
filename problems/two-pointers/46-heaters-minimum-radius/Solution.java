class Solution {
    public int findRadius(int[] houses, int[] heaters) {
        Arrays.sort(houses);
        Arrays.sort(heaters);
        int j = 0;
        int m = heaters.length;
        int radius = 0;
        for (int h : houses) {
            while (j + 1 < m && Math.abs(heaters[j + 1] - h) <= Math.abs(heaters[j] - h)) {
                j++;
            }
            int dist = Math.abs(heaters[j] - h);
            if (dist > radius) {
                radius = dist;
            }
        }
        return radius;
    }
}
