class CircularQueueWithSum {
    private int[] data;
    private int k;
    private int head;
    private int count;
    private int total;

    public CircularQueueWithSum(int k) {
        this.k = k;
        this.data = new int[k];
        this.head = 0;
        this.count = 0;
        this.total = 0;
    }

    public boolean enQueue(int value) {
        if (count == k) return false;
        int tail = (head + count) % k;
        data[tail] = value;
        count++;
        total += value;
        return true;
    }

    public boolean deQueue() {
        if (count == 0) return false;
        total -= data[head];
        head = (head + 1) % k;
        count--;
        return true;
    }

    public int sum() {
        return total;
    }

    public int front() {
        return count > 0 ? data[head] : -1;
    }

    public int rear() {
        if (count == 0) return -1;
        int tail = (head + count - 1) % k;
        return data[tail];
    }

    public boolean isEmpty() {
        return count == 0;
    }

    public boolean isFull() {
        return count == k;
    }
}
