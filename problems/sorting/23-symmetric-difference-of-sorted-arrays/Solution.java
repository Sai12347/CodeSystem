class Solution {
    public int[] symmetricDifference(int[] a, int[] b) {
        int na = a.length, nb = b.length;
        int[] buf = new int[na + nb];
        int i = 0, j = 0, k = 0;
        while (i < na && j < nb) {
            if (a[i] < b[j]) {
                if (k == 0 || buf[k - 1] != a[i]) buf[k++] = a[i];
                i++;
            } else if (a[i] > b[j]) {
                if (k == 0 || buf[k - 1] != b[j]) buf[k++] = b[j];
                j++;
            } else {
                int v = a[i];
                while (i < na && a[i] == v) i++;
                while (j < nb && b[j] == v) j++;
            }
        }
        while (i < na) {
            if (k == 0 || buf[k - 1] != a[i]) buf[k++] = a[i];
            i++;
        }
        while (j < nb) {
            if (k == 0 || buf[k - 1] != b[j]) buf[k++] = b[j];
            j++;
        }
        return Arrays.copyOf(buf, k);
    }
}
