class CircularStreamReader {
    private int cap;
    private int[] buf;
    private int r;
    private int w;
    private int count;

    public CircularStreamReader(int capacity) {
        this.cap = capacity;
        this.buf = new int[capacity];
        this.r = 0;
        this.w = 0;
        this.count = 0;
    }

    public boolean write(int val) {
        if (count == cap) return false;
        buf[w] = val;
        w = (w + 1) % cap;
        count++;
        return true;
    }

    public int read() {
        if (count == 0) return -1;
        int val = buf[r];
        r = (r + 1) % cap;
        count--;
        return val;
    }

    public int size() {
        return count;
    }

    public boolean isFull() {
        return count == cap;
    }

    public boolean isEmpty() {
        return count == 0;
    }
}
