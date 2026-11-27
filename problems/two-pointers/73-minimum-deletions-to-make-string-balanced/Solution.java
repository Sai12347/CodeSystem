class Solution {
    public int minimumDeletions(String s) {
        int rightA = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == 'a') {
                rightA++;
            }
        }
        int leftB = 0;
        int ans = rightA;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == 'a') {
                rightA--;
            } else {
                leftB++;
            }
            if (leftB + rightA < ans) {
                ans = leftB + rightA;
            }
        }
        return ans;
    }
}
