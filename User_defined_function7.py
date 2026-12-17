def Addition(No1, No2):
   Result = 0
   Result = No1 + No2
   return Result

def Subtraction(No1, No2):
   Result = 0
   Result = No1 - No2
   return Result

def main():

   Value1 = int(input("Enter first number"))
   Value2 = int(input("Enter second number"))

   Ans = Addition(Value1, Value2)  #function call

   print("addition is :", Ans)

   Ans = Subtraction(Value1, Value2)  #function call
   
   print("Subtraction is :", Ans)

if __name__ == "__main__":    #starter
   main()                     #starter
 #this code is reusable