my_guests = ["Matin", "Mahan", "Ali", "Reza"]
print(f'{my_guests[0]} please join us for dinner.')
print(f'{my_guests[1]} please join us for dinner.')
print(f'{my_guests[2]} please join us for dinner.')
print(f'{my_guests[3]} please join us for dinner.')

print("--------------------")

print(f'The Absent Guest= {my_guests[2]}')
my_guests[3] = "Amir"

print("--------------------")

print("We have found a larger dinner table.")
my_guests.insert(0, "Kosar")
my_guests.insert(3, "Zahra")
my_guests.append("Melika")

print("--------------------")

print("Unfortunately," \
" the new dining table won't arrive in time," \
" so you can invite a maximum of two people.")

print(f'{my_guests.pop()} unfortunately, we cannot invite you to dinner.')
print(f'{my_guests.pop()} unfortunately, we cannot invite you to dinner.')
print(f'{my_guests.pop()} unfortunately, we cannot invite you to dinner.')
print(f'{my_guests.pop()} unfortunately, we cannot invite you to dinner.')
print(f'{my_guests.pop()} unfortunately, we cannot invite you to dinner.')

print("--------------------")

print(f'{my_guests[0]} please join us for dinner.')
print(f'{my_guests[1]} please join us for dinner.')

print("--------------------")

del my_guests[1]
del my_guests[0]

print(my_guests)
#End 7-3

print(f'len= {len(my_guests)}')