f = open("movies.txt")
file = open("movies.txt")
fi = open("movies.txt")

cnt = 0
for s in f:
    cnt += 1
print(f'Число строк данных (без заголовка): {cnt-1}\n')

cnt = 0
for s in file:
    if cnt == 0 :
        for i in range(len(s.split(";"))-1):
            print(s.split(";")[i], end=" ")
        print(s.split(";")[-1], end="")
    cnt += 1
print()
with open('movies.txt') as fi:
    cnt = 0
    for s in fi:
        if cnt == 0:
            cnt += 1
            continue

        if cnt == 1:
            min_year = int(s.split(';')[1])
            max_year = int(s.split(';')[1])
            for i in range(len(s.split(";")) - 1):
                print(s.split(";")[i], end=" ")
            print(s.split(";")[-1], end="")
        if cnt == 2 or cnt == 3 or cnt == 4 or cnt == 5:
            for i in range(len(s.split(";")) - 1):
                print(s.split(";")[i], end=" ")
            print(s.split(";")[-1], end="")
        if int(s.split(';')[1]) < min_year:
            min_year = int(s.split(';')[1])
        if int(s.split(';')[1]) > max_year:
            max_year = int(s.split(';')[1])
        # print(s)
        cnt += 1
    print(f'\nМинимальный год выпуска: {min_year}\nМаксимальный год выпуска: {max_year}')