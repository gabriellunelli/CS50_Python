s = input('Input: ')

vogals = ['a', 'e', 'i', 'o', 'u']


print('Output: ', end='')
for c in s:
    if c.lower() in vogals:
        continue
    else:
        print(c, end='')

print()