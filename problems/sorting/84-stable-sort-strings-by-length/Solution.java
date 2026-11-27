class Solution {
    public String[] sortStringsByLength(String[] words) {
        @SuppressWarnings("unchecked")
        List<String>[] buckets = new ArrayList[101];
        for (String w : words) {
            int len = w.length();
            if (buckets[len] == null) buckets[len] = new ArrayList<>();
            buckets[len].add(w);
        }
        String[] res = new String[words.length];
        int idx = 0;
        for (int len = 1; len <= 100; len++) {
            if (buckets[len] != null) {
                for (String w : buckets[len]) {
                    res[idx++] = w;
                }
            }
        }
        return res;
    }
}
