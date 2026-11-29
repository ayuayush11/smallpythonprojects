## Rent calculator ##
# Hostel Room rent
# Electricity Bill
# Food Ordered
# Numbers Of Person Sharing Room

Rent = int(input("hostel room rent is:"))
Food_Bill = int(input("Food ordered Bill:"))
Electricity_Bill = int(input("electricity bill:"))
charge_per_unit_consumed = int(input("charge per unit consumed:"))
total_person = int(input("number of person sharing:"))
total_bill = (Electricity_Bill * charge_per_unit_consumed)


total_expenses = (Rent + Food_Bill + Electricity_Bill)// total_person

print("each person has to pay=",total_expenses)



