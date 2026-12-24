"""
Problem
- You're given a string s, need to return every substring of s that is an anagram of p 
    - anagram = contains the same letters with same counts (order doesn't matter)

Strategy
- if we slide a window of frequencies across s, if we initialize a window of size p, we can then compare the maps to one another
    - this would cost len(s) * len(p) we need to loop thru the p's frequency map each time. Can we improve?

- s = "baca" , p = "ac"
- If we turn our p into a single key via 26 buckets (1, 0, 1, 0, 0, ...)
- we can turn the initial s into their buckets as well (0, 1, 1, 0, ...)
- then we have two pointers left, right, which represent the boundaries of our window
- as we slide out we can take s[left] - ord('a') to get the index, we can subtract 1 from that bucket, we can add 1 to what is sitting a s[right]
- we can then turn our s's list into a tuple and see 
- but then comparing two tuples is also O(len(p)) so is the same time complexity?

- what about the have/need pattern?
- need = the unique num of chars in p that need to be satisfied {a:1, c:1}, need = 2
- have is the chars that match + their freqs {a:1} have = 1

so as we slide thru s, once the window is large enough (right - left >= len(p))
    - we remove the freq of s[left] if it exists in p's frequency
        - if it falls below threshold we subtract have
        - we don't have to del anything since we're tracking have/need
    - we add the freq of s[right] if it's in p's frequency
        - if it == the frequency of p's then we increment have

if have == need, then we can append left to res


Trace s_freqs = {a:1} | p_freqs = {a:1, c:1}
have = 1, need = 2
loop from len(p) to the end, right = 2,3

right = 2
    - left = right - len(p) (2 - 2 = 0)
    - left (b) not in p_freqs, can increment
    - right (c) is in p_frequs, increment, see that c:1 == c:1, have += 1
    - see that have == need, then append result
right = 3
    - left = 1
    - left (a) in p_freqs, decrement, see that it's < p_freqs, have -= 1
    - right (a) in p_freqs, increment, see that it's == p_freqs, have += 1
    - see that have == need, then append result

ok so this sliding window will result in a cleaner O(len(s)) time complexity since we are now comparing have and need which are O(1) time. Time is O(len(p)) since our frequency maps will never get larger than this


Cases
- if len(p) > len(s) then we can early return
"""

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        res = []

        if len(p) > len(s):
            return res
        
        p_freqs, s_freqs = {}, {}
        # Fill out p
        for c in p:
            p_freqs[c] = 1 + p_freqs.get(c, 0)

        have, need = 0, len(p_freqs)

        # Fill out s
        for i in range(len(p)):
            key = s[i]

            if key in p_freqs:
                s_freqs[key] = 1 + s_freqs.get(key, 0)

                if s_freqs[key] == p_freqs[key]:
                    have += 1
        
        # if the initial window matches
        if have == need:
            res.append(0)

        # now we go thru the main loop
        for right in range(len(p), len(s)):
            # remove and add
            left = right - len(p)
            to_remove = s[left]
            to_add = s[right]

            if to_remove in p_freqs:
                # we're guaranteed to have it exist here
                
                # this means that once we decrement we no longer have enough
                if s_freqs[to_remove] == p_freqs[to_remove]:
                    have -= 1

                s_freqs[to_remove] -= 1

            if to_add in p_freqs:
                s_freqs[to_add] = 1 + s_freqs.get(to_add, 0)
                
                if s_freqs[to_add] == p_freqs[to_add]:
                    have += 1

            if have == need:
                res.append(left+1)
                
        
        return res
