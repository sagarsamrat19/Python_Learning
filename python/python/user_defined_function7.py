def Addition(No1, No2):
    Result = 0
    Result = No1 + No2
    return Result

def Substraction(No1, No2):
    Result = 0
    Result = No1 - No2
    return Result

def main():
    value1 = int(input("Enter the first number:"))
    value2 = int(input("Enter the second number:"))
    Ans = Addition(value1,value2)
    print("Addition is:",Ans)

    Ans = Substraction(value1,value2)
    print("Subtraction is:",Ans)
    

if __name__ == "__main__": #starter of like entry point funtion
    main()