s = input('camelCase: ')

print('snake_case: ', end='')
for c in s:
    if c.startswith(c.capitalize()):
        print(f'_{c.lower()}', end='')

    else:
        print(c, end='')

print()