import psutil
import time

def system_stats():
    print("\n===== SYSTEM MONITOR =====")

    # CPU usage
    cpu = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu}%")

    # RAM usage
    ram = psutil.virtual_memory()
    print(f"RAM Usage: {ram.percent}%")
    print(f"Used: {ram.used // (1024**2)} MB / Total: {ram.total // (1024**2)} MB")

    # Disk usage
    disk = psutil.disk_usage('/')
    print(f"Disk Usage: {disk.percent}%")

    # Battery (laptops only)
    battery = psutil.sensors_battery()
    if battery:
        print(f"Battery: {battery.percent}%")
        print(f"Charging: {battery.power_plugged}")
    else:
        print("Battery: Not detected")

if __name__ == "__main__":
    while True:
        system_stats()
        time.sleep(5)