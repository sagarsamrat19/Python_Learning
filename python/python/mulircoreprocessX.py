import time
import multiprocessing
import os

def SumCube(No):
    Sum = 0
    print("PID of :",os.getpid())
    for i in range(1,No+1):
        Sum = Sum + (i ** 3)
    return Sum


def main():
    print("PID of main process PID",os.getpid())
    start_time = time.perf_counter()
    Data = [10000000,20000000,30000000,40000000]
    Result = []

    Pobj = multiprocessing.Pool()
    Result = Pobj.map(SumCube,Data)

    Pobj.close()
    Pobj.join()
    
    print(Result)
    End_time = time.perf_counter()
    print(f"Time required for : {End_time-start_time:.4f}")

if __name__ == "__main__":
    main()
