import os
def demo():
    print("PID is ID : ",os.getpid())


print("Perent Process ID: ",os.getpid())
demo()