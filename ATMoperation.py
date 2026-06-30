# set-up values

PIN = "1234"
Max_Attempt = 3
Balance = 1000.0

Attempt = 0
while Attempt < Max_Attempt:
    Code = input ("Enter your 4-digit PIN:")
    if Code == PIN:
       print("Logged_in Successfully!")
       break
    else:
        Attempt = Attempt + 1
        print("Incorrect PIN.")
        if Attempt < Max_Attempt:
            print("Attempt Left:", Max_Attempt -Attempt)
if Attempt == Max_Attempt:
    print("Account Locked. Too many wron PIN:")


else:
    while True:
        print(f"\n--- ATM MENUE ---(Bal: {Balance})")
        print("1. Chheck Balance")
        print("2. Deposit")
        print("3. Withdrawal")
        print("4. Quit")
            
        Choice = input("Choose an option (1-4):")
       
            
        if Choice == "1":
            print("your Bal is:", Balance)

        elif Choice == "2":
            Amount = float(input("Enter amount to deposit:"))
            if  Amount > 0:
              Balance = Balance + Amount
              print("Deposit Successful.")
              print("New Bal:", Balance)
            else:
               print("Invalid Amount.")
             
        elif Choice == "3":
             Amount = float(input("Enter the Amout to withdral."))
             if Amount > Balance:
                print("Insufficent funds")
             elif Amount <= 0:
                print("invalid Amount")
             else:
                Balance = Balance - Amount
                print("Withdrwal Successfully!")
                print("YourNew Bal is:", Balance)

        elif Choice == "4":
             print("Thank you for Banking with us!")
             exit()
    k
         
    


    




                

                
                




    

        

                


            

                 


                
            