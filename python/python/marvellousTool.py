def filterX(func,data):
    fdata = list()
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
    Ret = 0
    for no in data:
        Ret = func(Ret,no)
    return Ret


CheckEven = lambda no: no % 2 == 0

Increment = lambda no: no + 1

Addition = lambda no1,no2: no1 + no2