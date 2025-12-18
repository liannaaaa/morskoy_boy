import csv
import random
from src.utils import create_empty_field, neighbors, SHIP, EMPTY, is_inside

SHIPS = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]


def can_place(field, cells):
    for x, y in cells:
        if not is_inside(x, y) or field[x][y] != EMPTY:
            return False
        for nx, ny in neighbors(x, y):
            if field[nx][ny] == SHIP:
                return False
    return True


def generate_bot_ships():
    field = create_empty_field()
    data = []
    ship_id = 1

    for size in SHIPS:
        placed = False
        while not placed:
            x = random.randint(0, 9)
            y = random.randint(0, 9)
            dx, dy = random.choice([(1,0), (0,1)])

            cells = [(x + i*dx, y + i*dy) for i in range(size)]

            if can_place(field, cells):
                for cx, cy in cells:
                    field[cx][cy] = SHIP
                    data.append((ship_id, cx, cy))
                placed = True
                ship_id += 1

    with open("data/bot_ships.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ship_id", "x", "y"])
        writer.writerows(data)

    return field

