class Solution {
    public int beautifulSubsets(int[] nums, int k) {
        Map<Integer, TreeMap<Integer, Integer>> groups = new HashMap<>();
        for (int x : nums) {
            groups.computeIfAbsent(x % k, r -> new TreeMap<>())
                  .merge(x, 1, Integer::sum);
        }
        int total = 1;
        for (TreeMap<Integer, Integer> bucket : groups.values()) {
            int skip = 1, take = 0;
            Integer prev = null;
            for (Map.Entry<Integer, Integer> e : bucket.entrySet()) {
                int v = e.getKey();
                int ways = (1 << e.getValue()) - 1;
                int prevTotal = skip + take;
                int newTake = (prev != null && v - prev == k) ? skip * ways : prevTotal * ways;
                skip = prevTotal;
                take = newTake;
                prev = v;
            }
            total *= (skip + take);
        }
        return total - 1;
    }
}
