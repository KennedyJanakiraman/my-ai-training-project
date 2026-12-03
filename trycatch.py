
username = "ken"

try:
    customername = int(username)
except ValueError:
    print("Value Error !!!")
else:
    print("username", username)
finally:
    print("validation completed") 
