import json

with open("playlist.json", 'r', encoding="utf-8") as f:
    loaded_data = json.load(f)
genres = []
for key, value in loaded_data.items():
    genres.append(key)
print(genres)
choice_genre = input("Выбери жанр трека: ")
for key, value in loaded_data.items():
    if key == choice_genre:
        for x in value:
            print(x)

add_track_name = input("Введите название добавленного трека: ")
add_track_genre = input("Введите жанр добавленного трека: ")

loaded_data.setdefault(add_track_genre, []).append(add_track_name)

with open("playlist.json", 'w', encoding="utf-8") as f:
    json.dump(loaded_data, f, ensure_ascii=False, indent=4)