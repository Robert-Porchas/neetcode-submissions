class MinStack:
    def __init__(self):
        self.entries = []
        self.minStack = []
        

    def push(self, val: int) -> None:
        self.entries.append(val)
        if self.minStack:
            self.minStack.append(min(val, self.minStack[len(self.minStack) - 1]))
        else: 
            self.minStack.append(val)

    def pop(self) -> None:
        number = self.entries.pop()
        self.minStack.pop()
        return number
        

    def top(self) -> int:
        if self.entries:
            return self.entries[len(self.minStack) - 1]
        

    def getMin(self) -> int:
        return self.minStack[len(self.minStack) - 1]
        
