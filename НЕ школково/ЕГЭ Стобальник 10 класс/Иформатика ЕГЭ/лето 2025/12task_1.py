string = '9'*102
while '33333' in string or '999' in string:
    if '33333' in string:
        string = string.replace('33333', '99', 1)
    else:
        string = string.replace('999', '3', 1)
print(string)