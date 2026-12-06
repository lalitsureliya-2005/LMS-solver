import sys

def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    adj = [[] for _ in range(n)]
    edges = []
    for _ in range(m):
        a = int(next(it)); b = int(next(it))
        adj[a].append(b)
        adj[b].append(a)
        edges.append((a, b))
    sys.setrecursionlimit(1 << 25)
    disc = [-1] * n
    low = [0] * n
    time = 0
    bridges = []

    def dfs(u, parent):
        nonlocal time
        disc[u] = low[u] = time
        time += 1
        for v in adj[u]:
            if disc[v] == -1:
                dfs(v, u)
                low[u] = low[u] if low[u] < low[v] else low[v]
                if low[v] > disc[u]:
                    bridges.append((u, v))
            elif v != parent:
                if low[u] > disc[v]:
                    low[u] = disc[v]

    for i in range(n):
        if disc[i] == -1:
            dfs(i, -1)

    out_lines = [str(len(bridges))]
    for u, v in bridges:
        out_lines.append(f"{u} {v}")
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()