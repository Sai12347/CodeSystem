class Solution {
    public int fixedPoint(int[] arr) {
        int lo = 0, hi = arr.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (arr[mid] < mid) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return (lo < arr.length && arr[lo] == lo) ? lo : -1;
    }
}
