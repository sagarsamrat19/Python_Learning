def CheckEven(no):
   return (no % 2 == 0)

def Increment(no):
    return no + 1

def Addition(no1,no2):
    return no1 + no2

def filterX(func,data):
    fdata = []
    for no in data:
        Ret = func(no)
        if(Ret):
            fdata.append(no)
    return fdata

def MapX(func,data):
    mdata = list()
    for no in data:
        Ret = func(no)
        mdata.append(Ret)
    return mdata

def ReduceX(func,data):
    rdata = 0
    for no in data:
        Ret = func(rdata,no)
        rdata = Ret
    return rdata

def main():
    
    Data = [1,2,3,4,5,5,6]
    print(f"input data is:{Data}")    
    Fdata = list(filterX(CheckEven,Data))

    print("After the filter data is:")
    print(Fdata)
    
    Mdata = list(MapX(Increment,Fdata))
    print("After the mapping data is:")
    print(Mdata)

    Rdata = ReduceX(Addition,Mdata)
    print("After the Reduced data is:")
    print(Rdata)



    

if __name__ == "__main__":
    main()