class Solution {
    public int[] mergeKSortedArrays(int[][] arrays) {
        if (arrays.length == 0) return new int[0];
        return mergeRange(arrays, 0, arrays.length - 1);
    }

    private int[] mergeRange(int[][] arrays, int l, int r) {
        if (l == r) return Arrays.copyOf(arrays[l], arrays[l].length);
        int mid = (l + r) >>> 1;
        return mergeTwo(mergeRange(arrays, l, mid), mergeRange(arrays, mid + 1, r));
    }

    private int[] mergeTwo(int[] a, int[] b) {
        int[] res = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) {
            if (a[i] <= b[j]) res[k++] = a[i++];
            else res[k++] = b[j++];
        }
        while (i < a.length) res[k++] = a[i++];
        while (j < b.length) res[k++] = b[j++];
        return res;
    }
}
