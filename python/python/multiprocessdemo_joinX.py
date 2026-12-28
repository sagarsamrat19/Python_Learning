import multiprocessing
import os
def SumEven():
    print("Sum Even process started with Started PID",os.getppid())
    print("PID of perent of sumeven is",os.getppid())


def SumOdd():
    print("SumOdd process started with Started PID",os.getppid())
    print("PID of perent of sumOdd is",os.getppid())

def main():
    print("Main process started with PID:",os.getpid())
    print("PID of parent process of main process",os.getppid())
    T1  = multiprocessing.Process(target=SumEven)
    T2  = multiprocessing.Process(target=SumOdd)
    T1.start()
    T2.start()
    T1.join()
    T2.join()
    print("Main process turminted")

if __name__ == "__main__":
    main()