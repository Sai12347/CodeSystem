class Solution {
    public String smallestConcatenation(String[] words) {
        String[] arr = Arrays.copyOf(words, words.length);
        Arrays.sort(arr, (a, b) -> (a + b).compareTo(b + a));
        StringBuilder sb = new StringBuilder();
        for (String w : arr) sb.append(w);
        return sb.toString();
    }
}
