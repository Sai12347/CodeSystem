class Solution {
    public long pickGifts(int[] gifts, int k) {
        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());
        for (int g : gifts) {
            pq.offer(g);
        }
        for (int i = 0; i < k; i++) {
            int top = pq.peek();
            if (top == 1) {
                break;
            }
            pq.poll();
            pq.offer((int) Math.sqrt(top));
        }
        long total = 0;
        for (int g : pq) {
            total += g;
        }
        return total;
    }
}
