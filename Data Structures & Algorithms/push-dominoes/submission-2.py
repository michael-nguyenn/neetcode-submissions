"""
Problem
- n dominoes in a line, can fall to the left or fall to the right
- can be pushed in either direction, same direction ones continue the cascade
- if one is in the middle of two directions, it remains up

Strategy
- L dominoes to the left of R dominoes will fall freely
- R dominoes to the right of L dominoes will fall freely
- If there is a . in between a R and a L there needs to be an odd number for the middle to stand

- find all the instances of L that fall before R, all those will be L
- 

- L . . . L will have all left <-- so L L L L L
- R . . . R will have all right --> so R R R R R
- L . . . R will go opposite ways so L . . . R
- R . . . L will go towards each other, they both fill in gap//2 so 

- we could add a L to the left side, and a R to the right side

"""

class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        res = ["L"] + list(dominoes) + ["R"]

        left, right = 0, 1
        while right < len(res):
            if res[right] != '.':
                self.simulate(left, right, res)
                left = right

            right += 1
        
        return "".join(res[1:-1])

    def simulate(self, i, j, res):
        # L . . . L left all the way
        if res[i] == "L" and res[j] == "L":
            for x in range(i, j):
                res[x] = "L"
        # R . . . R right all the way
        elif res[i] == "R" and res[j] == "R":
            for x in range(i, j):
                res[x] = "R"
        # R . . . L there they actuall fall
        elif res[i] == "R" and res[j] == "L":
            # to_fill is (right - left - 1) // 2, that's how many times we need to fill in
            to_fill = (j - i - 1) // 2

            for gap in range(1, to_fill + 1):
                res[i + gap] = "R"
                res[j - gap] = "L"
        # L . . . R we do nothing here
        else:
            return

