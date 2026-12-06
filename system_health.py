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


print(header)
print("Hostname:", hostname)
print("Operating System:", os)
print("Kernal Version:", kernal)
print("Archietecture:", machine)
print("Date:", date)
print()
print(footer)