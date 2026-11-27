class SnakeGame {
    private int w, h, score, foodIdx;
    private int[][] food;
    private ArrayDeque<Integer> body;
    private Set<Integer> bodySet;

    public SnakeGame(int width, int height, int[][] food) {
        this.w = width;
        this.h = height;
        this.food = food;
        this.foodIdx = 0;
        this.score = 0;
        this.body = new ArrayDeque<>();
        this.bodySet = new HashSet<>();
        body.offerFirst(0);
        bodySet.add(0);
    }

    public int move(String direction) {
        int head = body.peekFirst();
        int r = head / w, c = head % w;
        if ("U".equals(direction)) r--;
        else if ("D".equals(direction)) r++;
        else if ("L".equals(direction)) c--;
        else if ("R".equals(direction)) c++;
        if (r < 0 || r >= h || c < 0 || c >= w) return -1;
        if (foodIdx < food.length && food[foodIdx][0] == r && food[foodIdx][1] == c) {
            foodIdx++;
            score++;
        } else {
            int tail = body.pollLast();
            bodySet.remove(tail);
        }
        int newHead = r * w + c;
        if (bodySet.contains(newHead)) return -1;
        body.offerFirst(newHead);
        bodySet.add(newHead);
        return score;
    }
}
