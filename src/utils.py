FIELD_SIZE = 10

EMPTY = 0
SHIP = 1
MISS = -1
HIT = 2


def create_empty_field():
    return [[EMPTY for _ in range(FIELD_SIZE)] for _ in range(FIELD_SIZE)]


def is_inside(x, y):
    return 0 <= x < FIELD_SIZE and 0 <= y < FIELD_SIZE


def neighbors(x, y):
    result = []
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            nx, ny = x + dx, y + dy
            if is_inside(nx, ny):
                result.append((nx, ny))
    return result


def print_field(field, hide_ships=False):
    print("  " + " ".join(map(str, range(FIELD_SIZE))))
    for i, row in enumerate(field):
        line = []
        for cell in row:
            if cell == EMPTY:
                line.append(".")
            elif cell == SHIP:
                line.append("." if hide_ships else "■")
            elif cell == MISS:
                line.append("o")
            elif cell == HIT:
                line.append("X")
        print(f"{i} " + " ".join(line))

