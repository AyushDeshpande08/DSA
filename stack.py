stack = []

def push(value):
    stack.append(value)
    print("Pushed:", value)

def pop():
    if len(stack) == 0:
        print("Stack is Empty")
    else:
        print("Popped:", stack.pop())

def peek():
    if len(stack) == 0:
        print("Stack is Empty")
    else:
        print("Top Element:", stack[-1])

def display():
    print("Stack:", stack)


push(10)
push(20)
push(30)

pop()
peek()
display()