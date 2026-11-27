class Solution {
    public long minimumFuelCost(int[][] roads, int seats) {
        int n = roads.length + 1;
        if (n <= 1) return 0;
        List<Set<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new HashSet<>());
        for (int[] r : roads) {
            graph.get(r[0]).add(r[1]);
            graph.get(r[1]).add(r[0]);
        }
        int[] degree = new int[n];
        for (int i = 0; i < n; i++) degree[i] = graph.get(i).size();
        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 1; i < n; i++) {
            if (degree[i] == 1) q.offer(i);
        }
        long[] people = new long[n];
        Arrays.fill(people, 1);
        long fuel = 0;
        while (!q.isEmpty()) {
            int node = q.poll();
            long cars = (people[node] + seats - 1) / seats;
            fuel += cars;
            int parent = graph.get(node).iterator().next();
            graph.get(parent).remove(node);
            people[parent] += people[node];
            degree[parent]--;
            if (parent != 0 && degree[parent] == 1) {
                q.offer(parent);
            }
        }
        return fuel;
    }
}
