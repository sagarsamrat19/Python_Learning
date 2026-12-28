#####################################################################################################################
#Author : Sagar Samrat
#Disc   : This function Demostrate Datatype and and Memory address ans size of byte enter variable
#Input  : NA
#OutPut : Datatype and and Memory address ans size of byte enter variable 
#####################################################################################################################


def Display(Value1,Value2,Value3):
    print(f"{type(Value2)}")
    print(f"{type(Value2)}")
    print(f"{type(Value3)}")


def main():
    print("Value1 = 5 : datatype as Integer")
    print("Value2 = 5.5 : datatype as float")
    print("Value3 = Python : datatype as str")
    Value1 = 5
    Value2 = 5.5
    Value3 = "Python"
    Display(Value1,Value2,Value3)

if __name__ == "__main__":
    main()