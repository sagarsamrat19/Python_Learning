import arthematic as ar
def main():
    value1 = int(input("Enter the first number:"))
    value2 = int(input("Enter the second number:"))
    Ans =ar.Addition(value1,value2)
    print("Addition is:",Ans)

    Ans =ar.Addition(value1,value2)
    print("Subtraction is:",Ans)
    
if __name__ == "__main__": #starter of like entry point funtion
    main()