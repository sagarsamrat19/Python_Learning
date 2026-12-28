from functools import reduce
CheckEven = lambda No: No %2 == 0

Increment = lambda No :No + 1

Addition = lambda A,B:A + B

def main():
    Data = [1,2,3,4,5,6]
    print("Input Data:",Data)
    #filter
    FData = list(filter(CheckEven,Data))
    print("Data after filter:",FData)
    #Map
    Mdata = list(map(Increment,FData))
    print("Data after Mapping:",Mdata)

    #reduce fun required functools ned to import
    Rdata = reduce(Addition,Mdata)
    print("Data after Reduce:",Rdata)


if __name__ == "__main__":
    main()