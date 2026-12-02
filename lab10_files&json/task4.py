with open("secret.txt", 'r', encoding="utf-8") as f:
    with open("secret_anonymized.txt", "w", encoding="utf-8") as file:
        for line in f:
            line = line.split(', ')
            file.write('********'+((line[1])[-2:])+", "+line[2][7]+"***"+(line[2])[((line[2]).index("@")):])