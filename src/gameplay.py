import csv
import random
from src.utils import HIT, MISS, SHIP, EMPTY, print_field, neighbors

def all_destroyed(field):
    return all(cell != SHIP for row in field for cell in row)

def mark_ship_surroundings(field, ship_coords):
    for x, y in ship_coords:
        for nx, ny in neighbors(x, y):
            if field[nx][ny] == EMPTY:
                field[nx][ny] = MISS

def find_ship(field, x, y):

    visited = set()
    to_visit = [(x, y)]
    ship_coords = []

    while to_visit:
        cx, cy = to_visit.pop()
        if (cx, cy) in visited:
            continue
        visited.add((cx, cy))
        if field[cx][cy] in (SHIP, HIT):
            ship_coords.append((cx, cy))
            
            for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                nx, ny = cx+dx, cy+dy
                if 0 <= nx < 10 and 0 <= ny < 10:
                    to_visit.append((nx, ny))
    return ship_coords

def shoot(field, x, y):
    if field[x][y] == SHIP:
        field[x][y] = HIT
        ship_coords = find_ship(field, x, y)
        
        if all(field[sx][sy] == HIT for sx, sy in ship_coords):
            mark_ship_surroundings(field, ship_coords)
        return "hit"
    if field[x][y] == EMPTY:
        field[x][y] = MISS
        return "miss"
    return "repeat"

def start_game(player_field, bot_field):
    turn = 1
    bot_memory = []

    with open("data/game_state.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "turn",
            "player_move", "player_result",
            "bot_move", "bot_result"
        ])

    while True:
        print("\nВаше поле:")
        print_field(player_field)

        print("\nПоле бота:")
        print_field(bot_field, hide_ships=True)

        
        while True:
            try:
                x, y = map(int, input("Ваш выстрел x y: ").split())
                res_p = shoot(bot_field, x, y)
                if res_p != "repeat":
                    break
            except:
                continue

        if all_destroyed(bot_field):
            print("Вы победили!")
            break

        
        while True:
            bx, by = random.randint(0,9), random.randint(0,9)
            res_b = shoot(player_field, bx, by)
            if res_b != "repeat":
                break

        if all_destroyed(player_field):
            print("Победил бот")
            break

        with open("data/game_state.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                turn,
                f"{x},{y}", res_p,
                f"{bx},{by}", res_b
            ])

        turn += 1

