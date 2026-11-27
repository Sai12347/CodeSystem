class Solution {
    public int[] kClosestElements(int[] nums, int k, int target) {
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>((a, b) -> {
            long da = Math.abs((long) a - (long) target);
            long db = Math.abs((long) b - (long) target);
            if (da != db) {
                return Long.compare(db, da);
            }
            return Integer.compare(b, a);
        });
        for (int x : nums) {
            if (maxHeap.size() < k) {
                maxHeap.offer(x);
            } else {
                int top = maxHeap.peek();
                long dx = Math.abs((long) x - (long) target);
                long dt = Math.abs((long) top - (long) target);
                if (dx < dt || (dx == dt && x < top)) {
                    maxHeap.poll();
                    maxHeap.offer(x);
                }
            }
        }
        int[] res = new int[k];
        for (int i = 0; i < k; i++) {
            res[i] = maxHeap.poll();
        }
        Arrays.sort(res);
        return res;
    }
}
