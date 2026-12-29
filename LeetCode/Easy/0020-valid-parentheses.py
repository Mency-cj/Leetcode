class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        stack = []
        for char in s:

            if char in "([{":
                stack.append(char)

            elif char in pairs:

                if not stack or stack[-1] != pairs[char]:
                    return False
                    break

                stack.pop()

        else:
            if stack == []:
                return True
            else:
                return False
        