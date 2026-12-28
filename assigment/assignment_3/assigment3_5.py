#####################################################################################################################
#Author : Sagar Samrat
#Disc   : This function Demostrate print() and return
#Input  : NA
#OutPut : Return addition Given paramter 
#####################################################################################################################


def Addition(No1,No2):
    print("This function Demostrating return value")
    return No1 + No2

def Display():
    print("This function  Demostaring print() function")

def main():
    Display()
    Ans = Addition(10,11)
    print(f"Addition is :{Ans}")


if __name__ == "__main__":
    main()