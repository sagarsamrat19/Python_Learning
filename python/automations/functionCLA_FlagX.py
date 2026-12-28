# python demo.py
# python demo.py --h
# python demo.py --u
# python demo.py 21 11


import sys

def main():
   if(len(sys.argv) == 1):
      print("Unable to procced")
      print("Use --h for getting help")
      print("Use --u for getting usage of automation script")
      return

   if(len(sys.argv) == 2):
      if(sys.argv[1] == "--h" or sys.argv[1] == "--H" or sys.argv[1] =="--help"):
           print("For division enter 2 number sepreated by space")
           print(f"Exmple : python {sys.argv[0]} 21 7")
           return
      elif (sys.argv[1] == "--u" or sys.argv[1] == "--U" or sys.argv[1] == "--usage"):
         print(f"Exmple : python {sys.argv[0]} 21 7")
         return
      
      else:
          print("Invalid flag")
      
   if(len(sys.argv) != 3):
          print("Invalid no of Argumnent")
          return

   print("-" * 41)
   print("------Marvellous automation system ------")
   print("-" * 41)

   No1 = int(sys.argv[1])

   No2 = int(sys.argv[2])

   Ans = No1 / No2
   print("Division is :",Ans)

   print("-" * 41)
   print("--------------- Thank You ---------------")
   print("-" * 41)

if __name__ == "__main__":
    main()