print("1.Enter the Temperature in celsius")
print("2.Enter the Temperature in fahrenheit")
choice=input("Enter the choice:")
if choice=="1":
      Temp =int(input("Please  Enter  The  Temperature IN Celsius:  "))
      if Temp<=13:
       print("The temperature is  inconvenient")
      elif Temp>=24 and Temp<=28:
        print("The temperature is  convenient")
      else:
       print("The temperature is mismatch")
else:
    Temp =int(input("Please  Enter  The  Temperature IN  fahrenheit :  "))
    if Temp <= 45:
       print("The temperature is not convenient")
    elif 60<Temp<70:
       print("The temperature is  convenient")
    else:
        print("The temperature is mismatch")

