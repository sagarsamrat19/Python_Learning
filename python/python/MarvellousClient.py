from marvellousTool  import *

CheckEven = lambda no: no % 2 == 0

Increment = lambda no: no + 1

Addition = lambda no1,no2: no1 + no2


def main():
    
    print("Welcome to custmaise moduler filer map reducde application")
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