# serial processing 
def add(a,b):
    ans = a +b
    print("Addition is:",ans)

def sub(a,b):
    ans = a - b
    print("Subtraction is :",ans)


def main():
    print("Main Thread started")
    add(20,11)
    sub(20,11)
    print("Main Thread Turminated")
    

if __name__ == "__main__":
    main()