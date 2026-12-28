def CheckEven(no):
   return (no % 2 == 0)

def Increment(no):
    return no + 1


def filterX(func,data):
    fdata = []
    for no in data:
        if(func(no)):
            fdata.append(no)
    return fdata

def MapX(func,data):
    mdata = list()
    for no in data:
        mdata.append(func(no))
    return mdata

def mapX(func,data):
    
    mdata = []
    
    for no in data:
        mdata.append(func(no))
    return mdata

def main():
    
    Data = [1,2,3,4,5,5,6]
    print(f"input data is:{Data}")    
    Fdata = list(filterX(CheckEven,Data))

    print("After the filter data is:")
    print(Fdata)
    
    Mdata = list(mapX(Increment,Fdata))
    print("After the mapping data is:")
    print(Mdata)
    

if __name__ == "__main__":
    main()