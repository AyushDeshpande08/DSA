from collections import deque

def reverse_queue(q: deque) -> deque:
    stack = []
    while q:
        stack.append(q.popleft())
    while stack:
        q.append(stack.pop())
    return q