class MovingAverage {
    private Deque<Integer> q = new ArrayDeque<>();
    private int size;
    private double sum = 0.0;

    public MovingAverage(int size) {
        this.size = size;
    }

    public double next(int val) {
        q.addLast(val);
        sum += val;
        if (q.size() > size) {
            sum -= q.pollFirst();
        }
        return sum / q.size();
    }
}
