class Solution:
    def deckRevealedIncreasing(self, deck: List[int]) -> List[int]:
        from collections import deque
        deck.sort(reverse=True)
        dq = deque()
        for card in deck:
            if dq:
                dq.appendleft(dq.pop())
            dq.appendleft(card)
        return list(dq)
