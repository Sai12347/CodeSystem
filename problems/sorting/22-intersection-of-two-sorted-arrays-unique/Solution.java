class Solution {
    public int[] intersectionSorted(int[] a, int[] b) {
        int na = a.length, nb = b.length;
        int[] buf = new int[Math.min(na, nb)];
        int i = 0, j = 0, k = 0;
        while (i < na && j < nb) {
            if (a[i] < b[j]) {
                i++;
            } else if (a[i] > b[j]) {
                j++;
            } else {
                if (k == 0 || buf[k - 1] != a[i]) buf[k++] = a[i];
                i++;
                j++;
            }
        }
        return Arrays.copyOf(buf, k);
    }
}
