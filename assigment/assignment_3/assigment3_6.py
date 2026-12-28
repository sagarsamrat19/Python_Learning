#####################################################################################################################
#Author : Sagar Samrat
#Disc   : This function Demostrate Datatype and and Memory address ans size of byte enter variable
#Input  : NA
#OutPut : Datatype and and Memory address ans size of byte enter variable 
#####################################################################################################################


def Display(Value):
    print(f"Data Type:{type(Value)}")
    print(f"Memory address :{id(Value)}")
    print(f"Size of variable is:{len(Value)}")


def main():
    value = input("Enter the value:")
    Display(value)

if __name__ == "__main__":
    main()