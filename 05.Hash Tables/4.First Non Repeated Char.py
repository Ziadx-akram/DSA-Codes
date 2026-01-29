def first_non_repeating_char(Str):
    check = {}
    for letter in Str:
        check[letter] = check.get(letter,0) + 1
    for letter in Str:
        if check[letter] == 1:
            return letter
    return None

print( first_non_repeating_char('leetcode') )

print( first_non_repeating_char('hello') )

print( first_non_repeating_char('aabbcc') )



"""
    EXPECTED OUTPUT:
    ----------------
    l
    h
    None

"""