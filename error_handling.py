import logging 

logging.basicConfig(
    filename="app.log",
    level=logging.ERROR,
    format="%(asctime)s-%(message)s"
)

try:
    a=int(input("Enter The First Number:"))
    b=int(input("Enter the Second Number:"))

    result=a/b
    print("Result:",result)

except ZeroDivisionError:
    logging.error("Tried to divide by Zero")
    print("Error:Cannot divide by zero ")

except ValueError:
    logging.error("Invalid Input Entered")
    print("Error:Please Enter Number Only")

except Exception as e:
    logging.error(str(e))
    print("Something Went Wrong")

else:
    print("Calculation Sucessfull")

finally:
    print("Program Done")
    



