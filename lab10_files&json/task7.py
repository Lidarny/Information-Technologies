import json

maintenance_cnt = 0
online_cnt = 0
offline_cnt = 0

with open("servers.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
for key, value in loaded_data.items():
    if value == "maintenance":
        maintenance_cnt += 1
    if value == "online":
        online_cnt += 1
    if value == "offline":
        offline_cnt += 1
print(f'Online: {online_cnt}\nOffline: {offline_cnt}\nMaintenance: {maintenance_cnt}')
list_offline = []
for key, value in loaded_data.items():
    if value == "offline":
        list_offline.append(key)

print(f'Offline: {list_offline}')