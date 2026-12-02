with open("olimp.txt", 'r', encoding='utf-8') as f:
    winner = int(((f.readline()).split())[2])

with open("olimp.txt", 'r', encoding='utf-8') as f:
    for line in f:
        if int(line.split()[2]) > winner:
            winner = int((line.split())[2])

with open("olimp.txt", 'r', encoding='utf-8') as f:
    for line in f:
        if int(line.split()[2]) == winner:
            print(line.split()[0], line.split()[1], line.split()[2])