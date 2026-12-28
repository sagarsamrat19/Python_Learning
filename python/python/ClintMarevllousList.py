# import marvellousList
from marvellousList import Summation

def main():    
    Data = list()
    Size = int(input("Enter the Number of elements:"))
    for i in range(Size):
        print("Enter the element:")
        no = int(input())
        Data.append(no)
    Ans = Summation(Data)
    print("Summation is :",Ans)

if __name__ == "__main__":
    main()



