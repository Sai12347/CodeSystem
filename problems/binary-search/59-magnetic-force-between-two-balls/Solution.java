class Solution {
    public int maxDistance(int[] position, int m) {
        int[] pos = position.clone();
        Arrays.sort(pos);
        int lo = 1, hi = (pos[pos.length - 1] - pos[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            int placed = 1, last = pos[0];
            for (int i = 1; i < pos.length; i++) {
                if (pos[i] - last >= mid) {
                    placed++;
                    last = pos[i];
                    if (placed == m) {
                        break;
                    }
                }
            }
            if (placed >= m) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;
    }
}
