# print("===== PERSONAL EXPENSE TRACKER =====")

# name = input("Enter your name: ")
# budget = int(input("Enter your monthly budget: "))
# total_expense = int(input("Enter total expenses: "))
# payment_method = input("Enter payment method (Cash/UPI): ")
# is_paid = input("Is payment completed? (yes/no): ")

# remaining_budget = budget - total_expense

# # 1. Validate expense amount using and
# if total_expense < budget and payment_method == "UPI" and is_paid:
#     print("Within budget, valid payment method, payment completed")
    
# # 2. Display budget status using if, elif and else
# if total_expense == budget: 
#     print("Budget fully used")
# elif total_expense < budget:
#     print(f"remaining Budget {remaining_budget}")
# else:
#     print(f"Budget exceeded by {abs(remaining_budget)}")
    
# # 3. Validate payment method using or
# if payment_method == "UPI" or payment_method == "Card":
#     print("Payment Supported")
# else:
#     print("payment method not supported")
# # 4. Check payment status using !=
# if is_paid != True:
#     print("payment completed")
# else:
#     print("payment failed")
# # 5. Display the user's name and remaining budget
# print(f"{name}'s remaining budget is {remaining_budget}")

expense = [500,300,600,30,200,3000]
expense.append(100)
print(expense)
expense.remove(300)
expense.pop(1)
print(expense)
expense[0] = 750
expense[2] = 900
print(len(expense))
total = sum(expense)
print(total)
print(max(expense))
print(min(expense))
print(total/len(expense))

        