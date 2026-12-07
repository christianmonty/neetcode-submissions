class Solution:
    def scoreOfParentheses(self, s: str) -> int:

        # ok invariant is if stack empty, stop score multiple
        # if stack still has open parenthesis, keep multiplier
        # if we add to empty stack, add to previous score
        # wait why are we storing the parentheses on stack? Just store values...
        # if we get new open parenthis, store a 1. If we get a close, pop stack (value) and if still something on stack (not empty) then we accumulate in running sum
        # if we close another parenthesis, we add to runsum
        # if stack fully empty, then we add value to total

        # Oh duh, trick is have both parentheses AND numbers on stack

        stack = []

        for char in s:
            if char == '(':
                stack.append('(')
            else:
                temp = 0
                if stack[-1] == '(':
                    stack.pop()
                    stack.append(1)
                else:
                    while stack and stack[-1] != '(':
                        temp += stack.pop()
                    stack.pop() # verify is safe
                    stack.append(temp * 2)
        return sum(stack)


        '''
        # initial attempt, didn't fully capture problem beyond 3 example cases shown

        stack = []

        total = mult = 0
        
        for char in s:
            if char == '(':
                stack.append('(')
            else: # must be closing parenthesis
                stack.pop()
                if mult > 0:
                    mult *= 2
                else:
                    mult = 1
                if not stack:
                    total += temp
                    temp = 0
                    mult = 0
        return total
        '''