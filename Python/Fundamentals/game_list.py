# Simple favorite games list program

games = ["GTA V", "FIFA", "Minecraft", "Valorant"]

print("My Favorite Games:")
for i, game in enumerate(games, start=1):
    print(f"{i}. {game}")

new_game = input("\nAdd a new game to the list: ")
games.append(new_game)

print("\nUpdated Games List:", games)

remove_game = input("Enter a game name to remove: ")
if remove_game in games:
    games.remove(remove_game)
    print(remove_game, "removed!")
else:
    print("Game not found in the list.")

print("Final Games List:", games)
