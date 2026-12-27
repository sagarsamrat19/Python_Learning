def addition(No1,No2):
    Result = None
    Result = No1 +No2
    return Result

def main():
    Ans = addition(No1=10,No2=11)
    print("Addition is :",Ans)

    Ans = addition(10.36,11.23)
    print("Addition is :",Ans)

    Ans = addition("Ganesh","Jay")
    print("Addition is :",Ans)
    

if __name__ == "__main__":
    main()