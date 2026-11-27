class Solution {
    public int maximumWhiteTiles(int[][] tiles, int carpetLen) {
        Arrays.sort(tiles, (a, b) -> Integer.compare(a[0], b[0]));
        int n = tiles.length;
        int cover = 0;
        int best = 0;
        int right = 0;
        for (int left = 0; left < n; left++) {
            long end = (long) tiles[left][0] + carpetLen - 1;
            while (right < n && tiles[right][1] <= end) {
                cover += tiles[right][1] - tiles[right][0] + 1;
                right++;
            }
            if (right < n && tiles[right][0] <= end) {
                int partial = (int) (end - tiles[right][0] + 1);
                if (cover + partial > best) {
                    best = cover + partial;
                }
            } else if (cover > best) {
                best = cover;
            }
            if (right > left) {
                cover -= tiles[left][1] - tiles[left][0] + 1;
            } else {
                right = left + 1;
            }
        }
        return best;
    }
}
