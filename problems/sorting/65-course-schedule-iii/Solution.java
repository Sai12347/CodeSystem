class Solution {
    public int scheduleCourse(int[][] courses) {
        int[][] sorted = new int[courses.length][2];
        for (int i = 0; i < courses.length; i++) {
            sorted[i][0] = courses[i][0];
            sorted[i][1] = courses[i][1];
        }
        Arrays.sort(sorted, (a, b) -> Integer.compare(a[1], b[1]));
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        int total = 0;
        for (int[] c : sorted) {
            total += c[0];
            maxHeap.offer(c[0]);
            if (total > c[1]) {
                total -= maxHeap.poll();
            }
        }
        return maxHeap.size();
    }
}
