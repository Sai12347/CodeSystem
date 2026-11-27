class Solution {
    public int[] deckRevealedIncreasing(int[] deck) {
        Arrays.sort(deck);
        Deque<Integer> dq = new ArrayDeque<>();
        for (int i = deck.length - 1; i >= 0; i--) {
            if (!dq.isEmpty()) {
                dq.addFirst(dq.pollLast());
            }
            dq.addFirst(deck[i]);
        }
        int[] res = new int[deck.length];
        int idx = 0;
        for (int card : dq) {
            res[idx++] = card;
        }
        return res;
    }
}
