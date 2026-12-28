import platform
import psutil

print("Processor:",platform.processor())
print("Architure:",platform.machine())
print("Physical cores",psutil.cpu_count(logical=False))
print("Logical Cores:",psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()
#Total Ram of currnt machine comming in mb need convet in the GB
print("Total RAM:",RAM.total/(1024 ** 3),"GB")
HDD = psutil.disk_usage("/")
#hardware the ralated the information using psutil and disk usage comming in the the mb need connvert in to the gb below formula used
print("Total Disk size:",HDD.total/(1024**3),"GB")
print("used size:",HDD.used/(1024**3),"GB")
print("free Disk size:",HDD.free/(1024**3),"GB")

      
