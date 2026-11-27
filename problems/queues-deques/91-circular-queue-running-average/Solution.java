class CircularMovingAverage {
    private int[] buf;
    private int size;
    private int head;
    private int count;
    private double total;

    public CircularMovingAverage(int size) {
        this.size = size;
        this.buf = new int[size];
        this.head = 0;
        this.count = 0;
        this.total = 0;
    }

    public double next(int val) {
        if (count == size) {
            total -= buf[head];
        } else {
            count++;
        }
        buf[head] = val;
        total += val;
        head = (head + 1) % size;
        return total / count;
    }
}
