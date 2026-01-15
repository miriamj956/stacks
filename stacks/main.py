class Stacks():
    def __init__(self, size):
        self.size = size
        self.stack = []
    def push(self, value):
        if len(self.stack) < self.size:
            self.stack.append(value)
        else:
            print("List is full.")
    def pop(self): 
        if len(self.stack) > 0:
            self.stack.pop(-1)
        else:
            print("There is nothing in the list")
    def isEmpty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False
    def isFull(self):
        if len(self.stack) > self.size:
            return True
        else:
            return False
    def peek(self):
        if len(self.stack) > 0:
            return(self.stack[-1])
        else:
            print("There is nothing in the list.")
    
stack = Stacks(5)
stack.pop()
print(stack.isEmpty())
print(stack.isFull())
stack.peek()
print(stack.stack)


