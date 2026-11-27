class Solution {
    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0;
        Map<Integer, List<Integer>> stopToBuses = new HashMap<>();
        for (int b = 0; b < routes.length; b++) {
            for (int stop : routes[b]) {
                stopToBuses.computeIfAbsent(stop, k -> new ArrayList<>()).add(b);
            }
        }
        if (!stopToBuses.containsKey(source) || !stopToBuses.containsKey(target)) return -1;
        Queue<int[]> q = new ArrayDeque<>();
        Set<Integer> seenStops = new HashSet<>();
        boolean[] seenBuses = new boolean[routes.length];
        q.offer(new int[]{source, 0});
        seenStops.add(source);
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int stop = cur[0], count = cur[1];
            if (stop == target) return count;
            for (int b : stopToBuses.getOrDefault(stop, Collections.emptyList())) {
                if (!seenBuses[b]) {
                    seenBuses[b] = true;
                    for (int nxt : routes[b]) {
                        if (seenStops.add(nxt)) {
                            q.offer(new int[]{nxt, count + 1});
                        }
                    }
                }
            }
        }
        return -1;
    }
}
