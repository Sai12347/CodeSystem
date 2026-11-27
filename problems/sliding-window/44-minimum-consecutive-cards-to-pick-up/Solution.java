class Solution {
    public int minimumCardPickup(int[] cards) {
        Map<Integer, Integer> lastSeen = new HashMap<>();
        int best = cards.length + 1;
        for (int i = 0; i < cards.length; i++) {
            Integer prev = lastSeen.put(cards[i], i);
            if (prev != null) {
                int dist = i - prev + 1;
                if (dist < best) {
                    best = dist;
                }
            }
        }
        return best <= cards.length ? best : -1;
    }
}
