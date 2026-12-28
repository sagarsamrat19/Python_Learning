import platform
import psutil

print("Processor:",platform.processor())
print("Archutecure:",platform.machine())
print("Physical core:",psutil.cpu_count(logical = False))
print("Logical cores",psutil.cpu_count(logical = True))
print("os :",platform.uname().index)