class Solution {
    public int[] duplicateZeros(int[] arr) {
        int n = arr.length;
        int dups = 0;
        int length = n - 1;
        for (int left = 0; left <= length - dups; left++) {
            if (arr[left] == 0) {
                if (left == length - dups) {
                    arr[length] = 0;
                    length--;
                    break;
                }
                dups++;
            }
        }
        int last = length - dups;
        for (int i = last; i >= 0; i--) {
            if (arr[i] == 0) {
                arr[i + dups] = 0;
                dups--;
                arr[i + dups] = 0;
            } else {
                arr[i + dups] = arr[i];
            }
        }
        return arr;
    }
}
