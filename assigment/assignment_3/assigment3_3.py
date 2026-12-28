#####################################################################################################################
#Author : Sagar Samrat
#Disc   : Demostrate the variable scope
#Input  : NA
#OutPut : NA
#####################################################################################################################
def fun():
    x = 10
    print(x)

def Display():
    print("Demostrating varibale scope\n" \
    "fun()\n" \
    "print(x)")

def main():
    fun()
    Display()




if __name__ == "__main__":
    main()