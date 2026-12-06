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
    k = int(next(it))

    # Count total nodes L by traversing from head
    L = 0
    cur = head
    while cur != -1:
        L += 1
        cur = nxt[cur]

    base = L // k
    extra = L % k

    cur = head
    out = []
    for i in range(k):
        size = base + (1 if i < extra else 0)
        if size == 0:
            out.append("EMPTY")
        else:
            vals = []
            for _ in range(size):
                vals.append(str(value[cur]))
                cur = nxt[cur]
            out.append(' '.join(vals))
    sys.stdout.write('\n'.join(out))

if __name__ == "__main__":
    main()