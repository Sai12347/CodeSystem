class Solution {
    public int countVowelStrings(int n) {
        long m = n;
        return (int) ((m + 4) * (m + 3) * (m + 2) * (m + 1) / 24);
    }
}
