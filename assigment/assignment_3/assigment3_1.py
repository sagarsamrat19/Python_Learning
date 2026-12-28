#####################################################################################################################
#Author : Saagar Samrat
#Input  : Accept two number
#OutPut : Return multiplication
#####################################################################################################################
def multiplication(No1,No2):
    return No1 * No2


def main():
    Ans = 0
    No1 = int(input("Enter the Fitst number:"))
    No2 = int(input("Enter the Second number:"))
    Ans = multiplication(No1,No1)
    print(f"Multiplication is :{Ans}")


if __name__ == "__main__":
    main()