def Area(PI= 3.14,redius): #Error position of defult argumnet always end of  args
    Result = None
    Result = PI * redius * redius
    return Result

def main():
    Ans = Area(10.5)
    print(Ans)

    Ans = Area(10.5,7.5)
    print(Ans)
    
    Ans = Area(PI=7.5,redius=10.5)
    print(Ans)

  
if __name__ == "__main__":
    main()
