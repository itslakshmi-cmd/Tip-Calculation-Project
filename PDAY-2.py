print("Welcome to the tip calculator!")
total_bil=int(input("what was the total bill? $"))
tip=int(input("How much tip would you like to give? 10 12 15"))
split_people=int(input("How many people to split the bill?"))
bill_with_tip=tip/100*total_bil+total_bil
print(bill_with_tip)