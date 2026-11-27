class Solution {
    public int[] threeEqualParts(int[] arr) {
        int n = arr.length;
        int ones = 0;
        for (int v : arr) {
            ones += v;
        }
        if (ones == 0) {
            return new int[]{0, 2};
        }
        if (ones % 3 != 0) {
            return new int[]{-1, -1};
        }
        int k = ones / 3;
        int p1 = -1;
        int p2 = -1;
        int p3 = -1;
        int seen = 0;
        for (int i = 0; i < n; i++) {
            if (arr[i] == 1) {
                seen++;
                if (seen == 1) {
                    p1 = i;
                } else if (seen == k + 1) {
                    p2 = i;
                } else if (seen == 2 * k + 1) {
                    p3 = i;
                }
            }
        }
        while (p3 < n) {
            if (arr[p1] != arr[p3] || arr[p2] != arr[p3]) {
                return new int[]{-1, -1};
            }
            p1++;
            p2++;
            p3++;
        }
        return new int[]{p1 - 1, p2};
    }
}
