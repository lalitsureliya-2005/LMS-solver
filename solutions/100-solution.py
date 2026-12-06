import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    r = int(data[0])
    c = int(data[1])
    grid = [list(map(int, list(data[2 + i]))) for i in range(r)]

    dist = [[-1] * c for _ in range(r)]
    q = deque()
    total_healthy = 0

    for i in range(r):
        for j in range(c):
            val = grid[i][j]
            if val == 2:
                dist[i][j] = 0
                q.append((i, j))
            elif val == 1:
                total_healthy += 1

    visited_healthy = 0
    max_dist = 0
    dirs = [(1,0),(-1,0),(0,1),(0,-1)]

    while q:
        x, y = q.popleft()
        cur_d = dist[x][y]
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if 0 <= nx < r and 0 <= ny < c:
                if grid[nx][ny] == 1 and dist[nx][ny] == -1:
                    nd = cur_d + 1
                    dist[nx][ny] = nd
                    visited_healthy += 1
                    if nd > max_dist:
                        max_dist = nd
                    q.append((nx, ny))

    if total_healthy == 0:
        print("0 0")
        return

    if visited_healthy == total_healthy:
        print(f"{max_dist} 0")
    else:
        survivors = total_healthy - visited_healthy
        print(f"-1 {survivors}")

if __name__ == "__main__":
    main()