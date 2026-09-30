my_list = ["London",
"Paris",
"Tokyo",
"New york City",
"Sydney",
"Dubai"]

my_list[3] = my_list[3].title()

my_list.append("Rome")

my_list.insert(0, "Tehran")

del my_list[5]

print(f'my favorite= {my_list.pop(0)}')
print(my_list.pop())

print(f'sorted= {sorted(my_list)}')

my_list.reverse()
print(f'reverse= {my_list}')

my_list.sort(reverse = True)
print(f'sort reverse= {my_list}')

my_list.sort()
print(f'sort= {my_list}')

print(len(my_list))