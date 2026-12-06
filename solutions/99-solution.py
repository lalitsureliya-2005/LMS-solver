import sys
from collections import deque

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    adj = [[] for _ in range(n)]
    for _ in range(m):
        try:
            u = next(it)
            v = next(it)
        except StopIteration:
            break
        if 0 <= u < n and 0 <= v < n:
            adj[u].append(v)
            adj[v].append(u)
    try:
        source = next(it)
    except StopIteration:
        source = 0
    dist = [-1] * n
    if 0 <= source < n:
        q = deque([source])
        dist[source] = 0
        while q:
            u = q.popleft()
            nd = dist[u] + 1
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = nd
                    q.append(v)
    sys.stdout.write(' '.join(map(str, dist)))

if __name__ == "__main__":
    solve()