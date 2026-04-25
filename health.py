import os
import psutil

print(os.path.exists("health.py"))
if os.path.exists("health.py"):
    with open("health.py", "r") as f:
        print(f.read())

cpu = psutil.cpu_percent(interval=1)
print(cpu)
if cpu > 80:
    print("CPU usage is high!")
else:
    print("CPU usage is normal.")

ram = psutil.virtual_memory().percent
print(ram)
if ram >= 90:
    print("RAM usage is high!")
else:
   print("Ram use is normal.") 
disk = psutil.disk_usage('/').percent
print(disk)
if disk >= 100:
    print("Disk usage is high!")
else:    print("Disk usage is normal.")     