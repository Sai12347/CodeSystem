class Solution:
    def minTransformationSteps(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        from collections import deque
        words = set(wordList)
        if endWord not in words:
            return -1
        q = deque([(beginWord, 0)])
        seen = {beginWord}
        while q:
            w, steps = q.popleft()
            if w == endWord:
                return steps
            for i in range(len(w)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c != w[i]:
                        nxt = w[:i] + c + w[i+1:]
                        if nxt in words and nxt not in seen:
                            seen.add(nxt)
                            q.append((nxt, steps + 1))
        return -1
