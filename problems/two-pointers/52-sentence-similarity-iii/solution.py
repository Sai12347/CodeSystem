class Solution:
    def areSentencesSimilar(self, sentence1: str, sentence2: str) -> bool:
        w1 = sentence1.split(" ")
        w2 = sentence2.split(" ")
        if len(w1) > len(w2):
            w1, w2 = w2, w1
        n1 = len(w1)
        n2 = len(w2)
        i = 0
        while i < n1 and w1[i] == w2[i]:
            i += 1
        j = 0
        while j < n1 - i and w1[n1 - 1 - j] == w2[n2 - 1 - j]:
            j += 1
        return i + j == n1
