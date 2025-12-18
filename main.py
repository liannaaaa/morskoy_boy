from src.ship_input import player_ship_input
from src.bot_generation import generate_bot_ships
from src.gameplay import start_game

def main():
    player_field = player_ship_input()
    bot_field = generate_bot_ships()
    start_game(player_field, bot_field)

if __name__ == "__main__":
    main()

