
s = 'abCD'
for i in range(len(s)):
    if s[i] == s[i].lower():
        print( s.lower())
    else:
        print( s.upper())