print("""
=========== PYTHON PRACTICE MENU ===========

STRING MANIPULATION
1  - First, Middle and Last Character
2  - Count Occurrences of Characters
3  - Reverse a String
4  - Split a String on Hyphens
5  - Remove Special Symbols / Punctuation

LIST MANIPULATION
6  - Reverse a List
7  - Square Every Item in a List
8  - Remove Empty Strings from List
9  - Add New Item After Specified Item
10 - Replace List Item with New Value

DICTIONARY MANIPULATION
11 - Check if Value Exists in Dictionary
12 - Get Key of Minimum Value
13 - Delete a List of Keys

TUPLE MANIPULATION
14 - Reverse a Tuple
15 - Access Value 20 from Tuple
16 - Swap Two Tuples

LOOP MANIPULATION
17 - Print First 10 Natural Numbers
18 - Print Even Numbers Till Input Number
19 - Print Odd Numbers Till Input Number
20 - Print Prime Numbers Till Input Number
21 - Print Multiplication Table

============================================
""")

choice = int(input("Enter Question Number (1-21): "))

# STRING MANIPULATION

if choice == 1:
    s = input("Enter a string: ")
    middle = len(s) // 2
    print("Result:", s[0] + s[middle] + s[-1])

elif choice == 2:
    s = input("Enter a string: ")
    for char in set(s):
        print(char, ":", s.count(char))

elif choice == 3:
    s = input("Enter a string: ")
    print("Reversed:", s[::-1])

elif choice == 4:
    s = input("Enter a hyphen-separated string: ")
    print(s.split("-"))

elif choice == 5:
    import string

    s = input("Enter a string: ")
    result = ""

    for ch in s:
        if ch not in string.punctuation:
            result += ch

    print("Clean String:", result)

# LIST MANIPULATION

elif choice == 6:
    lst = [1, 2, 3, 4, 5]
    print("Original:", lst)
    print("Reversed:", lst[::-1])

elif choice == 7:
    lst = [1, 2, 3, 4, 5]
    squared = [x**2 for x in lst]
    print("Squared List:", squared)

elif choice == 8:
    lst = ["Ali", "", "Ahmed", "", "Sara"]
    result = [x for x in lst if x != ""]
    print(result)

elif choice == 9:
    lst = ["Ali", "Ahmed", "Sara"]

    item = input("Enter existing item: ")
    new_item = input("Enter new item: ")

    if item in lst:
        index = lst.index(item)
        lst.insert(index + 1, new_item)

    print(lst)

elif choice == 10:
    lst = ["Ali", "Ahmed", "Sara"]

    old = input("Enter item to replace: ")
    new = input("Enter new item: ")

    if old in lst:
        index = lst.index(old)
        lst[index] = new

    print(lst)

# DICTIONARY MANIPULATION

elif choice == 11:
    d = {"a": 10, "b": 20, "c": 30}

    value = int(input("Enter value to search: "))

    if value in d.values():
        print("Value exists")
    else:
        print("Value does not exist")

elif choice == 12:
    d = {"a": 100, "b": 20, "c": 50}

    key = min(d, key=d.get)

    print("Key with minimum value:", key)

elif choice == 13:
    d = {"a": 1, "b": 2, "c": 3, "d": 4}

    keys = input("Enter keys to delete (comma separated): ").split(",")

    for key in keys:
        d.pop(key.strip(), None)

    print(d)

# TUPLE MANIPULATION

elif choice == 14:
    tup = (10, 20, 30, 40, 50)

    print("Original:", tup)
    print("Reversed:", tup[::-1])

elif choice == 15:
    tup = (10, 20, 30, 40, 50)

    print("Value:", tup[1])

elif choice == 16:
    tuple1 = (1, 2, 3)
    tuple2 = (4, 5, 6)

    tuple1, tuple2 = tuple2, tuple1

    print("Tuple1:", tuple1)
    print("Tuple2:", tuple2)

# LOOP MANIPULATION

elif choice == 17:
    i = 1

    while i <= 10:
        print(i)
        i += 1

elif choice == 18:
    n = int(input("Enter a number: "))

    for i in range(2, n + 1, 2):
        print(i)

elif choice == 19:
    n = int(input("Enter a number: "))

    for i in range(1, n + 1, 2):
        print(i)

elif choice == 20:
    n = int(input("Enter a number: "))

    for num in range(2, n + 1):
        is_prime = True

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num)

elif choice == 21:
    n = int(input("Enter a number: "))

    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")

else:
    print("Invalid Choice")
