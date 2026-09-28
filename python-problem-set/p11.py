first = True
while first == True or n == None:
    try:
        n = int(input("Enter a number: "))
        break
    except ValueError:
        print("Please enter a valid integer.")
        n = None
    first = False

for i in range(1, n + 1):
  print(i)