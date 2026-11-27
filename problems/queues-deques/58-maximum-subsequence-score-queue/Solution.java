class Solution {
    public long maxScore(int[] nums1, int[] nums2, int k) {
        int n = nums1.length;
        int[][] pairs = new int[n][2];
        for (int i = 0; i < n; i++) {
            pairs[i][0] = nums2[i];
            pairs[i][1] = nums1[i];
        }
        Arrays.sort(pairs, (a, b) -> Integer.compare(b[0], a[0]));
        PriorityQueue<Integer> pq = new PriorityQueue<>(k);
        long curSum = 0;
        long maxScore = 0;
        for (int[] p : pairs) {
            pq.offer(p[1]);
            curSum += p[1];
            if (pq.size() > k) {
                curSum -= pq.poll();
            }
            if (pq.size() == k) {
                maxScore = Math.max(maxScore, curSum * (long) p[0]);
            }
        }
        return maxScore;
    }
}
