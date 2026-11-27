class Solution {
    public int minMutation(String startGene, String endGene, String[] bank) {
        Set<String> valid = new HashSet<>(Arrays.asList(bank));
        if (!valid.contains(endGene)) return -1;
        Queue<String> q = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        q.offer(startGene);
        seen.add(startGene);
        int d = 0;
        char[] chars = {'A', 'C', 'G', 'T'};
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                String cur = q.poll();
                if (cur.equals(endGene)) return d;
                char[] arr = cur.toCharArray();
                for (int i = 0; i < 8; i++) {
                    char orig = arr[i];
                    for (char c : chars) {
                        if (c != orig) {
                            arr[i] = c;
                            String nxt = new String(arr);
                            if (valid.contains(nxt) && seen.add(nxt)) {
                                q.offer(nxt);
                            }
                        }
                    }
                    arr[i] = orig;
                }
            }
            d++;
        }
        return -1;
    }
}
