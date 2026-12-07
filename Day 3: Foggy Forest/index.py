map = []

with open("input", "r", encoding="utf-8") as f:
    lines = f.read().strip().split("\n")
    for line in lines:
        row = []
        for ch in line:
            row.append(ch)
        map.append(row)


def countSquares(map, includeRotation=False):
    res = 0
    rows = len(map)
    cols = len(map[0])

    for r in range(rows):
        for c in range(cols):
            if map[r][c] != "#":
                continue

            if not includeRotation:
                d = 1
                while r + d < rows and c + d < cols:
                    if (
                        map[r][c + d] == "#"
                        and map[r + d][c] == "#"
                        and map[r + d][c + d] == "#"
                    ):
                        res += 1
                    d += 1
            else:
                for dr in range(rows - r):
                    for dc in range(1, cols - c):
                        if r + dr + dc < rows and c - dr >= 0:
                            if (
                                map[r + dr][c + dc] == "#"
                                and map[r + dc][c - dr] == "#"
                                and map[r + dr + dc][c + dc - dr] == "#"
                            ):
                                res += 1

    return res


print(countSquares(map))
print(countSquares(map, True))
