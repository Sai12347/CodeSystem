class DynamicCircularQueue {
    private int[] data;
    private int cap;
    private int head;
    private int count;

    public DynamicCircularQueue(int initialCapacity) {
        this.cap = Math.max(1, initialCapacity);
        this.data = new int[this.cap];
        this.head = 0;
        this.count = 0;
    }

    public void push(int val) {
        if (count == cap) {
            int newCap = cap * 2;
            int[] newData = new int[newCap];
            for (int i = 0; i < count; i++) {
                newData[i] = data[(head + i) % cap];
            }
            data = newData;
            head = 0;
            cap = newCap;
        }
        int idx = (head + count) % cap;
        data[idx] = val;
        count++;
    }

    public int pop() {
        if (count == 0) return -1;
        int val = data[head];
        head = (head + 1) % cap;
        count--;
        return val;
    }

    public int front() {
        if (count == 0) return -1;
        return data[head];
    }

    public int size() {
        return count;
    }

    public boolean isEmpty() {
        return count == 0;
    }
}
