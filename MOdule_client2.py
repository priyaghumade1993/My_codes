import Arithmatic as AR

def main():

   Value1 = int(input("Enter first number"))
   Value2 = int(input("Enter second number"))

   Ans =AR.Addition(Value1, Value2)  #function call

   print("addition is :", Ans)

   Ans =AR.Subtraction(Value1, Value2)  #function call
   
   print("Subtraction is :", Ans)

if __name__ == "__main__":    #starter
   main()                     #starter
 #this code is reusable