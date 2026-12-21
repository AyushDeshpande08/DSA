from collections import deque

def generate_binary(n: int) -> list[str]:
    q = deque(["1"])
    result = []
    for _ in range(n):
        curr = q.popleft()
        result.append(curr)
        q.append(curr + "0")
        q.append(curr + "1")
    return result