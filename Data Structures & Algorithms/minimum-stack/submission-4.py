class MinStack:

    def __init__(self):
        self.stack = []
       

    def push(self, val: int) -> None:
        if not self.stack:
            # If stack is empty, this value is both the value and the minimum
            self.stack.append((val, val))
        else:
            # Look at the previous minimum, compare it with the new value
            previous_minimum = self.stack[-1][1]
            new_minimum = min(val, previous_minimum)
            # Push both the value and the new minimum
            self.stack.append((val, new_minimum))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        # Return just the value (the first item in the tuple)
        return self.stack[-1][0]

    def getMin(self) -> int:
        # Return just the minimum (the second item in the tuple)
        return self.stack[-1][1]



        
