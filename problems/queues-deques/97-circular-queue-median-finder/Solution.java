class CircularMedianTracker {
    private int k;
    private ArrayDeque<Integer> q = new ArrayDeque<>();
    private List<Double> sorted = new ArrayList<>();

    public CircularMedianTracker(int windowSize) {
        this.k = windowSize;
    }

    public void add(int val) {
        if (q.size() == k) {
            int old = q.pollFirst();
            int idx = Collections.binarySearch(sorted, (double) old);
            if (idx < 0) idx = -idx - 1;
            sorted.remove(idx);
        }
        q.offerLast(val);
        int ins = Collections.binarySearch(sorted, (double) val);
        if (ins < 0) ins = -ins - 1;
        sorted.add(ins, (double) val);
    }

    public double findMedian() {
        int n = sorted.size();
        if (n == 0) return 0.0;
        if (n % 2 == 1) return sorted.get(n / 2);
        return (sorted.get(n / 2 - 1) + sorted.get(n / 2)) / 2.0;
    }

    public int size() {
        return sorted.size();
    }
}
