def fib(n):
    grandparent = 0
    parent = 1
    current = n

    for _ in range(n - 1):
        current = parent + grandparent
        grandparent, parent = parent, current
    return current
