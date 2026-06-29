import psutil
import sqlite3

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

conn = sqlite3.connect('ecocloud.db')
cursor = conn.cursor()

cursor.execute(
    "INSERT INTO metrics (cpu, memory, disk) VALUES (?, ?, ?)",
    (cpu, memory, disk)
)

conn.commit()
conn.close()

print(f"CPU: {cpu}%")
print(f"Memory: {memory}%")
print(f"Disk: {disk}%")
print("Data saved successfully!")
