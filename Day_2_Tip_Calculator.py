print("Welcome to the Tip Calculator!")
bill = float(input("Enter the total bill amount : $"))
tip = int(input("What percent tip would you like to give? (Only enter the number)"))
people = int(input("Enter number of people to split the bill : "))

tip_fraction = tip/100
tip_amount = tip_fraction * bill
total_bill_amount = bill + tip_amount
bill_per_person = total_bill_amount / people
final_amount = round(bill_per_person, 2)

print(f"Each person should pay ${final_amount}")
