class Solution {
    public int numTilePossibilities(String tiles) {
        int[] freq = new int[26];
        for (int i = 0; i < tiles.length(); i++) {
            freq[tiles.charAt(i) - 'A']++;
        }
        return dfs(freq);
    }

    private int dfs(int[] freq) {
        int total = 0;
        for (int i = 0; i < 26; i++) {
            if (freq[i] > 0) {
                freq[i]--;
                total += 1 + dfs(freq);
                freq[i]++;
            }
        }
        return total;
    }
}
