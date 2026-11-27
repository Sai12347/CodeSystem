class Solution {
    public int minMovesToMakePalindrome(String s) {
        char[] a = s.toCharArray();
        int left = 0;
        int right = a.length - 1;
        int moves = 0;
        while (left < right) {
            int k = right;
            while (k > left && a[k] != a[left]) {
                k--;
            }
            if (k == left) {
                char tmp = a[left];
                a[left] = a[left + 1];
                a[left + 1] = tmp;
                moves++;
            } else {
                while (k < right) {
                    char tmp = a[k];
                    a[k] = a[k + 1];
                    a[k + 1] = tmp;
                    k++;
                    moves++;
                }
                left++;
                right--;
            }
        }
        return moves;
    }
}
