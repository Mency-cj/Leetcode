class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        numbers = set()
        for ch in s:
            if ch.isdigit():
                numbers.add(int(ch))
        digits = sorted(numbers, reverse=True)
        if len(digits) < 2:
            return -1
        return digits[1]
        
        