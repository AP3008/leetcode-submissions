# ascii_lowercase: an array in python built in string module. string.ascii_lowercase, that contains all of the lower case letters in the english alphabet. i is the char that we would be at, i-1 is the one before and i - 25 is from the end of the alphabet to the next letter. This maps to the neightbour infront of it. 
near = {ch: {ascii_lowercase[i - 1], ascii_lowercase[i - 25]} for i, ch in enumerate(ascii_lowercase)}

class Solution:
    def resultingString(self, s: str) -> str:
        # not my solution
        stack = ['']
        # we take a look at the first letter of the array
        for ch in s:
            # If the top of the stack contains any of the letters that are 'near' the char we are looking at, we need to remove it and the top of the stack. This keeps on working because we continue to check the previous values.
            # We don't need to check if the stack is empty because we init. it with a value that will never be popped off.
            if stack[-1] in near[ch]:
                stack.pop()
            else:
                # If the value is valid we can safetly append it to the stack
                stack.append(ch)
        # We join the res list we get at the end. 
        return ''.join(stack)