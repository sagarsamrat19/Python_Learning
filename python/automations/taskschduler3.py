import schedule
import datetime
import time


def Display():
    print("Jay ganesh....")



def main():
    print("Inside task schduler:", datetime.datetime.now())

    schedule.every(5).seconds.do(Display) # Wait 

if __name__ =="__main__":
    main()