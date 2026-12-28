def Area(redius, PI):
    Result = None
    Result = PI * redius * redius
    return Result

def main():
    Ans = Area(10.5,3.14)
    print("Area of circle is :",Ans)

    Ans = Area(PI=3.14,redius=10.5)
    print("Area of circle is :",Ans)


if __name__ == "__main__":
    main()
