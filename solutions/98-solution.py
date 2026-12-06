import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    R = int(data[0]); C = int(data[1])
    grid = [data[2 + i].decode() for i in range(R)]
    if grid[0][0] == '#' or grid[R-1][C-1] == '#':
        print(-1)
        return
    visited = [[False]*C for _ in range(R)]
    q = deque()
    q.append((0, 0, 0))
    visited[0][0] = True
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]
    while q:
        r, c, d = q.popleft()
        if r == R-1 and c == C-1:
            print(d)
            return
        nd = d + 1
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and not visited[nr][nc] and grid[nr][nc] == '.':
                visited[nr][nc] = True
                q.append((nr, nc, nd))
    print(-1)

if __name__ == "__main__":
    main()