import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    head = int(next(it))
    value = [0] * n
    nxt = [0] * n
    for i in range(n):
        value[i] = int(next(it))
        nxt[i] = int(next(it))
    order = []
    cur = head
    while cur != -1:
        order.append(cur)
        cur = nxt[cur]
    idx = 0
    g = 1
    while idx < n:
        actual = g if idx + g <= n else n - idx
        if actual % 2 == 0:
            order[idx:idx + actual] = reversed(order[idx:idx + actual])
        idx += actual
        g += 1
    sys.stdout.write(' '.join(map(str, order)) + '\n')
    sys.stdout.write(' '.join(str(value[i]) for i in order))

if __name__ == "__main__":
    main()