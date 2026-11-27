class Solution {
    public int minSetSize(int[] arr) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : arr) {
            freq.merge(x, 1, Integer::sum);
        }
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        maxHeap.addAll(freq.values());
        int target = (arr.length + 1) / 2;
        int removed = 0;
        int sets = 0;
        while (removed < target) {
            removed += maxHeap.poll();
            sets++;
        }
        return sets;
    }
}
