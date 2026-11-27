class FrontMiddleBackQueue {
    private Deque<Integer> left = new ArrayDeque<>();
    private Deque<Integer> right = new ArrayDeque<>();

    public FrontMiddleBackQueue() {}

    private void balance() {
        while (left.size() > right.size()) {
            right.addFirst(left.pollLast());
        }
        while (right.size() > left.size() + 1) {
            left.addLast(right.pollFirst());
        }
    }

    public void pushFront(int val) {
        left.addFirst(val);
        balance();
    }

    public void pushMiddle(int val) {
        if (left.size() == right.size()) {
            right.addFirst(val);
        } else {
            left.addLast(val);
        }
        balance();
    }

    public void pushBack(int val) {
        right.addLast(val);
        balance();
    }

    public int popFront() {
        if (left.isEmpty() && right.isEmpty()) return -1;
        int res = !left.isEmpty() ? left.pollFirst() : right.pollFirst();
        balance();
        return res;
    }

    public int popMiddle() {
        if (left.isEmpty() && right.isEmpty()) return -1;
        int res;
        if (left.size() == right.size()) {
            res = left.pollLast();
        } else {
            res = right.pollFirst();
        }
        balance();
        return res;
    }

    public int popBack() {
        if (left.isEmpty() && right.isEmpty()) return -1;
        int res = right.pollLast();
        balance();
        return res;
    }
}
