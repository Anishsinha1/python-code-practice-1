email = input(" please enter the email address :  ")
email2 = False
while not email2:
    if"@"in email and "." in email:
        print("The email is  validate")
        break
    else:
      print("The email is not validate")
      email = input(" please enter the email address :  ")
      break

