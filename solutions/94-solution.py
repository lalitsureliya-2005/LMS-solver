import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    m = int(data[1])
    adj = [[] for _ in range(n + 1)]
    radj = [[] for _ in range(n + 1)]
    idx = 2
    for _ in range(m):
        u = int(data[idx]); v = int(data[idx + 1]); idx += 2
        adj[u].append(v)
        radj[v].append(u)

    visited = [False] * (n + 1)
    order = []

    for start in range(1, n + 1):
        if visited[start]:
            continue
        stack = [(start, 0)]
        while stack:
            node, state = stack.pop()
            if state == 0:
                if visited[node]:
                    continue
                visited[node] = True
                stack.append((node, 1))
                for nb in adj[node]:
                    if not visited[nb]:
                        stack.append((nb, 0))
            else:
                order.append(node)

    visited2 = [False] * (n + 1)
    comp_cnt = 0
    max_sz = 0

    for v in reversed(order):
        if visited2[v]:
            continue
        size = 0
        stack = [v]
        visited2[v] = True
        while stack:
            node = stack.pop()
            size += 1
            for nb in radj[node]:
                if not visited2[nb]:
                    visited2[nb] = True
                    stack.append(nb)
        comp_cnt += 1
        if size > max_sz:
            max_sz = size

    sys.stdout.write(f"{comp_cnt} {max_sz}")

if __name__ == "__main__":
    solve()