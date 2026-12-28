def CheckEven(no):
    if(no % 2 == 0):
        return True
    else:
        return False
    
def main():
    
    Data = [1,2,3,4,5,5,6]
    print(f"input data is:{Data}")
    # Fdada = []
    # for no in Data:
    #     if(CheckEven(no)):
    #         Fdada.append(no)
    # print(Fdada)
    
    Fdata = list(filter(CheckEven,Data))
    print(Fdata)
if __name__ == "__main__":
    main()