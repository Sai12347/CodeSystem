class TwoStackDeque {
    private List<Integer> frontSt = new ArrayList<>();
    private List<Integer> backSt = new ArrayList<>();

    public TwoStackDeque() {}

    public void pushFront(int val) {
        frontSt.add(val);
    }

    public void pushBack(int val) {
        backSt.add(val);
    }

    private void rebalance() {
        if (frontSt.isEmpty() && backSt.isEmpty()) return;
        List<Integer> all = new ArrayList<>();
        for (int i = frontSt.size() - 1; i >= 0; i--) all.add(frontSt.get(i));
        all.addAll(backSt);
        frontSt.clear();
        backSt.clear();
        int mid = all.size() / 2;
        for (int i = mid - 1; i >= 0; i--) frontSt.add(all.get(i));
        for (int i = mid; i < all.size(); i++) backSt.add(all.get(i));
    }

    public int popFront() {
        if (frontSt.isEmpty()) rebalance();
        if (frontSt.isEmpty()) {
            return backSt.isEmpty() ? -1 : backSt.remove(0);
        }
        return frontSt.remove(frontSt.size() - 1);
    }

    public int popBack() {
        if (backSt.isEmpty()) rebalance();
        if (backSt.isEmpty()) {
            return frontSt.isEmpty() ? -1 : frontSt.remove(0);
        }
        return backSt.remove(backSt.size() - 1);
    }

    public int getFront() {
        if (frontSt.isEmpty()) rebalance();
        if (frontSt.isEmpty()) {
            return backSt.isEmpty() ? -1 : backSt.get(0);
        }
        return frontSt.get(frontSt.size() - 1);
    }

    public int getBack() {
        if (backSt.isEmpty()) rebalance();
        if (backSt.isEmpty()) {
            return frontSt.isEmpty() ? -1 : frontSt.get(0);
        }
        return backSt.get(backSt.size() - 1);
    }

    public boolean isEmpty() {
        return frontSt.isEmpty() && backSt.isEmpty();
    }
}
