class Solution {
    public int numFriendRequests(int[] ages) {
        Arrays.sort(ages);
        int n = ages.length;
        int left = 0;
        int right = 0;
        int total = 0;
        for (int age : ages) {
            if (age < 15) {
                continue;
            }
            int lo = age / 2 + 7;
            while (left < n && ages[left] <= lo) {
                left++;
            }
            while (right < n && ages[right] <= age) {
                right++;
            }
            total += right - left - 1;
        }
        return total;
    }
}
