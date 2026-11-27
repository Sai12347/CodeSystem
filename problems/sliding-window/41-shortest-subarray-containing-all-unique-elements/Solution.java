class Solution {
    public int shortestSubarrayWithAllDistinct(int[] nums) {
        Set<Integer> uniq = new HashSet<>();
        for (int v : nums) uniq.add(v);
        int need = uniq.size();
        Map<Integer, Integer> freq = new HashMap<>();
        int have = 0, l = 0, best = nums.length;
        for (int r = 0; r < nums.length; r++) {
            int val = nums[r];
            int c = freq.getOrDefault(val, 0);
            if (c == 0) have++;
            freq.put(val, c + 1);
            while (have == need) {
                if (r - l + 1 < best) best = r - l + 1;
                int out = nums[l];
                int nc = freq.get(out) - 1;
                freq.put(out, nc);
                if (nc == 0) have--;
                l++;
            }
        }
        return best;
    }
}
