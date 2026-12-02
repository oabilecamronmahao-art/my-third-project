#Budget and expense evaluator version 1.0 

print("Hello, Welcome to MahaoBanking. Your money, your control.")

name = input("\nWhat's your name? ")

total_income = int(input("\nWhat's your monthly income: R"))

print("\n\nPlease fill in how much you spend on the following expenses.")

rent = int(input("\nRent: R"))
groceries = int(input("Groceries: R"))
entertainment = int(input("Entertainment: R"))

expenses = ["rent", "groceries", "entertainment"]

expense_numerical_values = [rent, groceries, entertainment]

total_expenses = (expense_numerical_values[0] + expense_numerical_values[1] + expense_numerical_values[2])

net_savings = (total_income - total_expenses)

percentage_expenses = round((total_expenses / total_income * 100),2)

if net_savings < 0:
    print("\nWarning, your monthly expenses exceed your income by: " + str((net_savings * -1)) + " Rands.\nYou are in debt.")
elif net_savings == 0:
    print("\nYour expenses are perfectly even with your income.")
elif net_savings > 0:
    print("\nYour income exceeds your expenses, your savings amount to: " + str(net_savings) + " Rands.\nCongratulations.")
    if percentage_expenses > 70:
        print("\nYour expenses exceed 70 percent of your income, taking up apporximately " + str(percentage_expenses) + "%")
        
        
print("\n\nUsername: " + name)
print("Total_Income: R" + str(total_income))
print("Total_Expenses: R" + str(total_expenses))
if net_savings < 0:
    print("Total_Debt: -R" + str(net_savings * -1))
else:    
    print("Total_Savings: R" + str(net_savings))
    
print("Percentage of Income used: R" + str(percentage_expenses) + "%")    

        


    
