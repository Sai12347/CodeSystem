class Solution {
    public int maximumCandies(int[] candies, long k) {
        long total = 0L;
        int maxC = 0;
        for (int c : candies) {
            total += c;
            if (c > maxC) maxC = c;
        }
        if (total < k) {
            return 0;
        }
        int lo = 1, hi = (int) Math.min(maxC, total / k);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            long cnt = 0L;
            for (int c : candies) {
                cnt += c / mid;
                if (cnt >= k) {
                    break;
                }
            }
            if (cnt >= k) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;
    }
}
