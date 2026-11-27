class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        n = len(word)

        def vowel_id(ch: str) -> int:
            if ch == "a":
                return 0
            if ch == "e":
                return 1
            if ch == "i":
                return 2
            if ch == "o":
                return 3
            if ch == "u":
                return 4
            return -1

        def at_least(min_k: int) -> int:
            v_cnt = [0] * 5
            distinct_v = 0
            consonants = 0
            left = 0
            total = 0
            for right, ch in enumerate(word):
                vid = vowel_id(ch)
                if vid >= 0:
                    if v_cnt[vid] == 0:
                        distinct_v += 1
                    v_cnt[vid] += 1
                else:
                    consonants += 1
                while distinct_v == 5 and consonants >= min_k:
                    total += n - right
                    lvid = vowel_id(word[left])
                    if lvid >= 0:
                        v_cnt[lvid] -= 1
                        if v_cnt[lvid] == 0:
                            distinct_v -= 1
                    else:
                        consonants -= 1
                    left += 1
            return total

        return at_least(k) - at_least(k + 1)
