class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        bracket = {'(': ')', '{': '}', '[': ']'}
        for char in s:
            if char in bracket:
                # Opening bracket - push to stack
                stack.append(char)
            else:
                # Closing bracket - check if it matches
                if not stack or bracket[stack.pop()] != char:
                    return False
        
        return len(stack) == 0