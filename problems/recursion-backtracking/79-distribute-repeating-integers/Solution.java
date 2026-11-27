class Solution {
    public boolean canDistribute(int[] nums, int[] quantity) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : nums) freq.merge(x, 1, Integer::sum);
        int minQ = Integer.MAX_VALUE, sumQ = 0;
        for (int q : quantity) {
            minQ = Math.min(minQ, q);
            sumQ += q;
        }
        List<Integer> list = new ArrayList<>();
        int sumC = 0;
        for (int c : freq.values()) {
            if (c >= minQ) {
                list.add(c);
                sumC += c;
            }
        }
        if (list.isEmpty() || sumC < sumQ) return false;
        list.sort(Collections.reverseOrder());
        int[] counts = new int[list.size()];
        for (int i = 0; i < counts.length; i++) counts[i] = list.get(i);

        int m = quantity.length;
        int[] qty = Arrays.copyOf(quantity, m);
        Arrays.sort(qty);
        for (int l = 0, r = m - 1; l < r; l++, r--) {
            int t = qty[l]; qty[l] = qty[r]; qty[r] = t;
        }
        if (counts[0] < qty[0]) return false;
        return dfs(0, qty, counts);
    }

    private boolean dfs(int idx, int[] qty, int[] counts) {
        if (idx == qty.length) return true;
        int need = qty[idx];
        Set<Integer> seen = new HashSet<>();
        for (int i = 0; i < counts.length; i++) {
            int c = counts[i];
            if (c >= need && seen.add(c)) {
                counts[i] = c - need;
                if (dfs(idx + 1, qty, counts)) return true;
                counts[i] = c;
            }
        }
        return false;
    }
}
