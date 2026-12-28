#####################################################################################################################
#Author : Sagar Samrat
#Disc   : This function Demostrate memory manges automatically by python
#Input  : NA
#OutPut : NA
#####################################################################################################################
import sys



def main():
    x = 100
    print(f"value x is:{x}")
    print(f"Datatype of x :{type(x)}")
    print(f"Size of x :{sys.getsizeof(x)}")
    x = "ten"
    print(f"value x is:{x}")
    print(f"Datatype of x :{type(x)}")
    print(f"Size of x :{(sys.getsizeof(x))}")
    x = 10
    print(f"value x is:{x}")
    print(f"Datatype of x :{type(x)}")
    print(f"Size of x :{(sys.getsizeof(x))}")
    print("Python automatically manging variable mmeory and increase size automatically")

    

if __name__ == "__main__":
    main()