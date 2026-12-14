class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        
        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                # It's an operand (number), so push it to the stack
                stack.append(int(token))
            else:
                # It's an operator. Pop the two numbers.
                # The FIRST pop is the RIGHT operand, the SECOND pop is the LEFT operand
                right = stack.pop()
                left = stack.pop()
                
                # Evaluate based on the specific operator
                if token == "+":
                    stack.append(left + right)
                elif token == "-":
                    stack.append(left - right)
                elif token == "*":
                    stack.append(left * right)
                elif token == "/":
                    # Use int(left / right) to truncate toward zero properly
                    stack.append(int(left / right))
                    
        # The final result is the only item left in the stack
        return stack[0]