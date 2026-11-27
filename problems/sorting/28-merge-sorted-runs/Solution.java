class Solution {
    public int[] mergeSortedRuns(int[] nums) {
        int n = nums.length;
        if (n <= 1) return Arrays.copyOf(nums, n);
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        int[] runs = new int[n + 1];
        int rc = 0;
        runs[rc++] = 0;
        for (int i = 1; i < n; i++) {
            if (arr[i] < arr[i - 1]) runs[rc++] = i;
        }
        runs[rc++] = n;

        int[] nextRuns = new int[n + 1];
        while (rc > 2) {
            int nrc = 0;
            nextRuns[nrc++] = 0;
            int numRuns = rc - 1;
            for (int rIdx = 0; rIdx < numRuns; rIdx += 2) {
                int l = runs[rIdx];
                if (rIdx + 1 < numRuns) {
                    int mid = runs[rIdx + 1];
                    int end = runs[rIdx + 2];
                    int i = l, j = mid, k = l;
                    while (i < mid && j < end) {
                        if (arr[i] <= arr[j]) tmp[k++] = arr[i++];
                        else tmp[k++] = arr[j++];
                    }
                    while (i < mid) tmp[k++] = arr[i++];
                    while (j < end) tmp[k++] = arr[j++];
                    nextRuns[nrc++] = end;
                } else {
                    int end = runs[rIdx + 1];
                    System.arraycopy(arr, l, tmp, l, end - l);
                    nextRuns[nrc++] = end;
                }
            }
            int[] sw = arr; arr = tmp; tmp = sw;
            int[] sr = runs; runs = nextRuns; nextRuns = sr;
            rc = nrc;
        }
        return arr;
    }
}
