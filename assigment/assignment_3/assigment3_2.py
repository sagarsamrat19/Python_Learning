#####################################################################################################################
#Author : Sagar Samrat
#Input  : Two function with argument and without argument
#OutPut : DisplayParamter with Parameter and Display without Parameter
#####################################################################################################################

def DisplayParamter(No1,No2):
    print(f"Paramter First :{No1}")
    print(f"Paramter Second :{No2}")
    return No1 + No2
   
def Display():
    print("This function  Demostrate without paramter")

def main():
    Ans = 0
    No1 = int(input("Enter the Fitst number:"))
    No2 = int(input("Enter the Second number:"))
    #This function with Paramter
    Ans = DisplayParamter(No1,No1)
    print(f"Addition is :{Ans}")
    #This function without Paramter
    Display()

if __name__ == "__main__":
    main()