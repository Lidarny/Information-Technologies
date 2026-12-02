cnt = 0
with open("server_log.txt", "r", encoding="utf-8") as f:
    with open("errors_only.txt", "w", encoding="utf-8") as file:
        for line in f:
            if "ERROR" in line or "CRITICAL" in line:
                cnt += 1
                file.write(line)

print(f'Найдено {cnt} критических ошибок')