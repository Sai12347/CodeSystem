class Solution {
    public int magicalString(int n) {
        if (n <= 3) {
            return 1;
        }
        int[] s = new int[n + 1];
        s[0] = 1;
        s[1] = 2;
        s[2] = 2;
        int head = 2;
        int tail = 3;
        int num = 1;
        int ones = 1;
        while (tail < n) {
            for (int c = 0; c < s[head]; c++) {
                s[tail] = num;
                if (num == 1 && tail < n) {
                    ones++;
                }
                tail++;
            }
            num = 3 - num;
            head++;
        }
        return ones;
    }
}
