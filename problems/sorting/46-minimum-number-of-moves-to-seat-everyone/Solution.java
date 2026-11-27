class Solution {
    public int minMovesToSeat(int[] seats, int[] students) {
        int[] a = Arrays.copyOf(seats, seats.length);
        int[] b = Arrays.copyOf(students, students.length);
        Arrays.sort(a);
        Arrays.sort(b);
        int moves = 0;
        for (int i = 0; i < a.length; i++) {
            moves += Math.abs(a[i] - b[i]);
        }
        return moves;
    }
}
