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
expenses = []
items = int(input('Number of items:\n'))

for n in range(items):
    value = float(input(f'Enter expense {n+1}: '))
    expenses.append(value)

# Calculate average
if len(expenses) > 0:
    average = sum(expenses) / len(expenses)
    print(f'The average is: {average:.2f}')
else:
    print('No expenses entered')