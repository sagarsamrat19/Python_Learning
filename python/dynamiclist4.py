def Summation(value):
    sum = 0
    for x in value:
        sum =  sum + x
    print("Summattion is :",sum)

def main():    
    Data = list()
    Size = int(input("Enter the Number of elements:"))
    for i in range(Size):
        print("Enter the element:")
        no = int(input())
        Data.append(no)
    Summation(Data)
    

if __name__ == "__main__":
    main()



