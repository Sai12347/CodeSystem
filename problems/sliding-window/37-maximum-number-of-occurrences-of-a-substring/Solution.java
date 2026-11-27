class Solution {
    public int maxFreq(String s, int maxLetters, int minSize, int maxSize) {
        int[] cnt = new int[26];
        int distinct = 0;
        Map<String, Integer> subCounts = new HashMap<>();
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int idx = s.charAt(i) - 'a';
            if (cnt[idx] == 0) distinct++;
            cnt[idx]++;
            if (i >= minSize) {
                int outIdx = s.charAt(i - minSize) - 'a';
                cnt[outIdx]--;
                if (cnt[outIdx] == 0) distinct--;
            }
            if (i >= minSize - 1 && distinct <= maxLetters) {
                String sub = s.substring(i - minSize + 1, i + 1);
                int c = subCounts.getOrDefault(sub, 0) + 1;
                subCounts.put(sub, c);
                if (c > best) best = c;
            }
        }
        return best;
    }
}
