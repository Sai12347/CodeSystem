class Solution {
    public int[] sortJumbled(int[] mapping, int[] nums) {
        int n = nums.length;
        long[][] pairs = new long[n][2];
        for (int i = 0; i < n; i++) {
            pairs[i][0] = mapVal(mapping, nums[i]);
            pairs[i][1] = i;
        }
        Arrays.sort(pairs, (a, b) -> {
            if (a[0] != b[0]) return Long.compare(a[0], b[0]);
            return Long.compare(a[1], b[1]);
        });
        int[] res = new int[n];
        for (int i = 0; i < n; i++) {
            res[i] = nums[(int) pairs[i][1]];
        }
        return res;
    }

    private long mapVal(int[] mapping, int x) {
        if (x == 0) return mapping[0];
        long res = 0;
        long place = 1;
        while (x > 0) {
            res += mapping[x % 10] * place;
            place *= 10;
            x /= 10;
        }
        return res;
    }
}
