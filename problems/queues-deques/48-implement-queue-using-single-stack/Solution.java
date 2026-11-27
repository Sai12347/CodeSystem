class QueueViaStack {
    private ArrayDeque<Integer> stack = new ArrayDeque<>();

    public QueueViaStack() {}

    public void push(int x) {
        stack.push(x);
    }

    public int pop() {
        int top = stack.pop();
        if (stack.isEmpty()) {
            return top;
        }
        int res = pop();
        stack.push(top);
        return res;
    }

    public int peek() {
        int top = stack.pop();
        if (stack.isEmpty()) {
            stack.push(top);
            return top;
        }
        int res = peek();
        stack.push(top);
        return res;
    }

    public boolean empty() {
        return stack.isEmpty();
    }
}
