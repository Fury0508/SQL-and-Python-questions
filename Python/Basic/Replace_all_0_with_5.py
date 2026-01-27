n = 1004
str_n = str(n)
res = ''
for char in str_n:
    if char == '0':
        res = res+'5'
    else:
        res = res+char
print(res)