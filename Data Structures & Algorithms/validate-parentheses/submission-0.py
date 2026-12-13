class Solution:
    def isValid(self, s: str) -> bool:
        pairs={
            '}':'{',
            ']':'[',
            ')':'(',
        }
        stack = [] # list act as stack using pop and append operation and will keep the order
        for ch in s:
            if ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    return False
            else:
                stack.append(ch)
        return not stack