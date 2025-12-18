import csv
from src.utils import create_empty_field, neighbors, SHIP, EMPTY

SHIPS = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]


def player_ship_input():
    field = create_empty_field()
    data = []
    ship_id = 1

    print("Ввод кораблей: формат x y (от 0 до 9)")

    for size in SHIPS:
        print(f"\nКорабль размера {size}")
        coords = []

        while len(coords) < size:
            try:
                x, y = map(int, input("x y: ").split())
            except ValueError:
                print("Ошибка ввода, попробуйте снова")
                continue

            if not (0 <= x < 10 and 0 <= y < 10):
                print("Вне поля")
                continue

            if field[x][y] == SHIP:
                print("Клетка уже занята")
                continue

        
            for nx, ny in neighbors(x, y):
                if field[nx][ny] == SHIP and (nx, ny) not in coords:
                    print("Корабли не могут касаться")
                    break
            else:
                
                field[x][y] = SHIP
                coords.append((x, y))
                data.append((ship_id, x, y))

        ship_id += 1

    with open("data/player_ships.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ship_id", "x", "y"])
        writer.writerows(data)

    return field

