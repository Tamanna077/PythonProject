# Expense tracker project

ExpenseList = [] # List of expense in the form of Dictionary
print("Welcome to expense tracker : ")

while True:
    print("========MENU=======")
    print("1. Add Expense: ")
    print("2. View all Expense:" )
    print("3. View total expense: ")
    print("4. Exit: ")
    print("===================")

    choice = int(input("Enter your choice: " ))

    if(choice == 1):
          date = input("Enter a date of Expendature: ")
          catregory = input("Enter a type of Expendature(Food, Travel, Shopping etc.): ")
          description = input("Provide more details about Your Expendature: ")
          amount = float(input("Enter the amount: "))
          Expense = {
               "date": date,
               "category" : catregory,
               "description": description,
               "amount": amount
          }
          ExpenseList.append(Expense)
          print(" HEYY...Expense is added successfully!! ")
   
    elif(choice == 2):
        if(len(ExpenseList) == 0):
              print("Please add Expense to the list!! ")
        else:
             print(" List of Expense: ")
             count = 0
             for i in ExpenseList:
                  print(f"No.{count} -> {i["date"]},{i["category"]},{i["description"]},{i["amount"]}")
                  count += 1

    elif(choice == 3):
         total = 0 
         for n in ExpenseList:
              total += n["amount"]         
         print(" Total Expendature is : ", total)

    elif(choice == 4):
         print("  Thank You for Visting. Have a nice day !! ")    
         break 
    
    else:
         print(" !! INVALID INPUT !! ")
         
          
          

               

          


    
