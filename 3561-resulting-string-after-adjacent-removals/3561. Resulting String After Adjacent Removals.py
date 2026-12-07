class Solution:
    def resultingString(self, s: str) -> str:
        
        stack = []

        for ch in s:

            if stack and (ord(stack[-1]) == ord(ch) + 1 or ord(stack[-1]) == ord(ch) - 1 or (ch == "z" and stack[-1] == "a") or (ch == "a" and stack[-1] == "z")) :
                stack.pop()
                continue
            stack.append(ch)
        
        return "".join(stack)