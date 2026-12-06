import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    grid = data[1:1 + n]
    if len(grid) < n:
        return
    # check start and end
    if grid[0][0] != '1' or grid[n-1][n-1] != '1':
        print(-1)
        return

    visited = [[False] * n for _ in range(n)]
    paths = []

    # direction order: D, L, R, U
    dirs = [('D', 1, 0), ('L', 0, -1), ('R', 0, 1), ('U', -1, 0)]

    def dfs(i, j, cur):
        if i == n - 1 and j == n - 1:
            paths.append(cur)
            return
        for ch, di, dj in dirs:
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < n and not visited[ni][nj] and grid[ni][nj] == '1':
                visited[ni][nj] = True
                dfs(ni, nj, cur + ch)
                visited[ni][nj] = False

    visited[0][0] = True
    dfs(0, 0, "")
    if not paths:
        print(-1)
    else:
        print(len(paths))
        for p in paths:
            print(p)

if __name__ == "__main__":
    solve()