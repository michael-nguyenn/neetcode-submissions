class StockSpanner:

    def __init__(self):
        self.stack = []  # pair: (price, span)

    def next(self, price: int) -> int:
        span = 1

        # top of the stack is <= price
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack[-1][1]
            self.stack.pop()
            
        self.stack.append((price, span))
        return span


"""
Monotonically decreasing stack
- everytime a higher stock price shows up (relative to the stack) we must resolve the stack until that stock price is the lowest stock price in the stack before we add to it.

stack = bottom -> [] <- top
stockSpanner.next(100) -> 1, stack = [(100, 1)]
stockSpanner.next(80) -> 1, stack = [(100, 1), (80, 1)]
stockSpanner.next(60) -> 1, stack = [(100, 1), (80, 1), (60, 1)]
stockSpanner.next(70) -> 2, stack = [(100, 1), (80, 1), (70, 2)]
stockSpanner.next(60) -> 1, stack = [(100, 1), (80, 1), (70, 2), (60, 1)]
stockSpanner.next(75) -> 4, stack = [(100, 1), (80, 1), (75, 4)]
"""