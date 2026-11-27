class Solution {
    public int[] subsetSumsSorted(int[] nums) {
        int n = nums.length;
        int[] res = new int[1 << n];
        int[] tmp = new int[1 << n];
        int size = 1;
        res[0] = 0;
        for (int x : nums) {
            int i = 0, j = 0, k = 0;
            while (i < size && j < size) {
                int a = res[i];
                int b = res[j] + x;
                if (a <= b) {
                    tmp[k++] = a;
                    i++;
                } else {
                    tmp[k++] = b;
                    j++;
                }
            }
            while (i < size) tmp[k++] = res[i++];
            while (j < size) tmp[k++] = res[j++] + x;
            int[] swap = res;
            res = tmp;
            tmp = swap;
            size <<= 1;
        }
        return res;
    }
}
