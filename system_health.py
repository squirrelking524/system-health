import socket
import platform
from datetime import datetime

header = "======= SYSTEM HEALTH REPORT ========\n"
footer = "======================"
hostname = socket.gethostname()
os = platform.system()
kernal = platform.release()
machine = platform.machine()
date = datetime.now()
formatted = date.strftime("%Y-%m-%d %H:%M:%S")


print(header)
print(f"Hostname: {hostname}")
print(f"Operating System: {os}")
print(f"Kernal Version: {kernal}")
print(f"Archietecture: {machine}")
print(f"Date: {formatted}")
print()
print(footer)