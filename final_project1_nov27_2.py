# Store amounts as float and str
number = 72.12
print(number)
print(type(number))
name = "Peter"
print(name)
print(type(name))

# Enter menu items
# choices = input('1. Add an expense \n2. View all expenses \n' \
# '3. Show total and average \n'
# '4. Show unique categories\n5. Save and exit\n')


# Enter expenses
expense1 = float(input('Accounts payable 1:\n'))
expense2 = float(input('Accounts payable 2:\n'))
expense3 = float(input('Accounts payable 3:\n'))
expense4 = float(input('Accounts payable 4:\n'))

# Calculate average
addition = expense1 + expense2 + expense3 + expense4
division = round(addition / 4) * 100
print(f'Total: {addition}, Average: {division}')