warning = 0
info = 0
error = 0
critical = 0
with open("server_log.txt", "r", encoding="utf-8") as f:
    for line in f:
        if (line.split())[2] == "INFO":
            info += 1
        if (line.split())[2] == "WARNING":
            warning += 1
        if (line.split())[2] == "ERROR":
            error += 1
        if (line.split())[2] == "CRITICAL":
            critical += 1
print(f"INFO: {info}\nWARNING: {warning}\nERROR: {error}\nCRITICAL: {critical}")