class MRUQueue {
    private List<Integer> list;

    public MRUQueue(int n) {
        list = new ArrayList<>(n);
        for (int i = 1; i <= n; i++) list.add(i);
    }

    public int fetch(int k) {
        int val = list.remove(k - 1);
        list.add(val);
        return val;
    }
}
