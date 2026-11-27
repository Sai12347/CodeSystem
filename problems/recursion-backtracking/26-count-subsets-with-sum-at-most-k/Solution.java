class Solution {
    public int countSubsetsAtMostK(int[] nums, int k) {
        int n = nums.length;
        int mid = n / 2;
        int[] left = gen(nums, 0, mid, k);
        int[] right = gen(nums, mid, n, k);
        Arrays.sort(left);
        Arrays.sort(right);
        int total = 0;
        int j = right.length - 1;
        for (int a : left) {
            while (j >= 0 && a + right[j] > k) j--;
            if (j < 0) break;
            total += j + 1;
        }
        return total - 1;
    }

    private int[] gen(int[] nums, int l, int r, int k) {
        int m = r - l;
        int[] buf = new int[1 << m];
        int size = 1;
        buf[0] = 0;
        for (int i = l; i < r; i++) {
            int x = nums[i];
            int cur = size;
            for (int j = 0; j < cur; j++) {
                int s = buf[j] + x;
                if (s <= k) buf[size++] = s;
            }
        }
        return Arrays.copyOf(buf, size);
    }
}
