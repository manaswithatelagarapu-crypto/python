# Exceptions
#1
try:
    x=10/0
except ZeroDivisionError:
 print("x cannot be divided by zero")
finally:
 print("program ended")