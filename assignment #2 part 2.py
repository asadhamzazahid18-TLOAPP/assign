print("""
================ PYTHON FULL ASSIGNMENT MENU ================

STRING OPERATIONS
1  - Pangram Check
2  - Replace Spaces with Hyphens
3  - Letters in One String but Not Both
4  - Larger String (No len)
5  - Count Uppercase & Lowercase
6  - Check Anagram
7  - Check Substring
8  - String Permutations (Lexicographic)
9  - String Length Without len()
10 - First 2 + Last 2 Characters

MATH OPERATIONS
11 - Area of Triangle
12 - Quotient & Remainder
13 - Identity Matrix
14 - LCM of Two Numbers
15 - Sum of Natural Numbers
16 - Amicable Numbers Check
17 - Perfect Squares in Range
18 - Armstrong Number Check

LIST OPERATIONS
19 - Largest Number
20 - Second Largest Number
21 - Largest Even & Odd
22 - Average of List
23 - Count Occurrences in List
24 - Remove Duplicates
25 - Odd Occurring Element
26 - Union of Two Lists
27 - Swap First & Last Element
28 - Longest Word in List
29 - Random Numbers List

DICTIONARY OPERATIONS
30 - Check Key Exists
31 - Add Key-Value Pair
32 - Sum of Dictionary Values
33 - Multiply Dictionary Values
34 - Create (x, x*x) Dictionary
35 - Concatenate Dictionaries

TUPLE OPERATION
36 - Number and Square Tuple List

============================================================
""")

choice = int(input("Enter Question Number (1-36): "))

# ================= STRING =================

if choice == 1:
    s = input("Enter string: ").lower()
    alpha = "abcdefghijklmnopqrstuvwxyz"
    print("Pangram" if all(a in s for a in alpha) else "Not Pangram")

elif choice == 2:
    print(input("Enter string: ").replace(" ", "-"))

elif choice == 3:
    s1 = set(input("String 1: "))
    s2 = set(input("String 2: "))
    print(s1.symmetric_difference(s2))

elif choice == 4:
    s1 = input("String 1: ")
    s2 = input("String 2: ")
    c1 = c2 = 0
    for _ in s1:
        c1 += 1
    for _ in s2:
        c2 += 1
    print(s1 if c1 > c2 else s2)

elif choice == 5:
    s = input("Enter string: ")
    u = l = 0
    for ch in s:
        if ch.isupper():
            u += 1
        elif ch.islower():
            l += 1
    print("Upper:", u, "Lower:", l)

elif choice == 6:
    s1 = sorted(input("String 1: ").lower())
    s2 = sorted(input("String 2: ").lower())
    print("Anagram" if s1 == s2 else "Not Anagram")

elif choice == 7:
    print("Found" if input("Main: ").find(
        input("Sub: ")) != -1 else "Not Found")

elif choice == 8:
    from itertools import permutations
    s = input("Enter string: ")
    for p in sorted(permutations(s)):
        print("".join(p))

elif choice == 9:
    s = input("Enter string: ")
    count = 0
    for _ in s:
        count += 1
    print("Length:", count)

elif choice == 10:
    s = input("Enter string: ")
    print(s[:2] + s[-2:] if len(s) >= 2 else "Too short")

# ================= MATH =================

elif choice == 11:
    a = float(input("A: "))
    b = float(input("B: "))
    c = float(input("C: "))
    s = (a + b + c) / 2
    print((s*(s-a)*(s-b)*(s-c)) ** 0.5)

elif choice == 12:
    a = int(input("A: "))
    b = int(input("B: "))
    print("Quotient:", a // b, "Remainder:", a % b)

elif choice == 13:
    n = int(input("Size: "))
    for i in range(n):
        for j in range(n):
            print(1 if i == j else 0, end=" ")
        print()

elif choice == 14:
    a = int(input("A: "))
    b = int(input("B: "))
    x, y = a, b
    while y:
        x, y = y, x % y
    print("LCM:", (a*b)//x)

elif choice == 15:
    n = int(input("N: "))
    print(n*(n+1)//2)

elif choice == 16:
    a = int(input("A: "))
    b = int(input("B: "))

    def sum_div(x):
        s = 0
        for i in range(1, x):
            if x % i == 0:
                s += i
        return s

    print("Amicable" if sum_div(a) == b and sum_div(b) == a else "Not Amicable")

elif choice == 17:
    a = int(input("Start: "))
    b = int(input("End: "))
    for i in range(a, b+1):
        if int(i**0.5)**2 == i:
            if sum(int(d) for d in str(i)) < 10:
                print(i)

elif choice == 18:
    n = int(input("Number: "))
    temp = n
    power = len(str(n))
    total = 0
    for d in str(n):
        total += int(d) ** power
    print("Armstrong" if total == temp else "Not Armstrong")

# ================= LIST =================

elif choice == 19:
    lst = list(map(int, input("Enter numbers: ").split()))
    print(max(lst))

elif choice == 20:
    lst = list(map(int, input("Enter numbers: ").split()))
    lst.sort()
    print(lst[-2])

elif choice == 21:
    lst = list(map(int, input("Enter numbers: ").split()))
    even = [x for x in lst if x % 2 == 0]
    odd = [x for x in lst if x % 2 != 0]
    print("Largest Even:", max(even))
    print("Largest Odd:", max(odd))

elif choice == 22:
    lst = list(map(int, input("Enter numbers: ").split()))
    print(sum(lst)/len(lst))

elif choice == 23:
    lst = list(map(int, input("Enter numbers: ").split()))
    x = int(input("Number: "))
    print(lst.count(x))

elif choice == 24:
    lst = list(map(int, input("Enter numbers: ").split()))
    print(list(set(lst)))

elif choice == 25:
    lst = list(map(int, input("Enter numbers: ").split()))
    res = 0
    for i in lst:
        res ^= i
    print(res)

elif choice == 26:
    a = set(map(int, input("List1: ").split()))
    b = set(map(int, input("List2: ").split()))
    print(a | b)

elif choice == 27:
    lst = list(map(int, input("Enter list: ").split()))
    lst[0], lst[-1] = lst[-1], lst[0]
    print(lst)

elif choice == 28:
    words = input("Enter words: ").split()
    print(max(words, key=len))

elif choice == 29:
    import random
    n = int(input("How many numbers: "))
    lst = [random.randint(1, 20) for _ in range(n)]
    print(lst)

# ================= DICTIONARY =================

elif choice == 30:
    d = {"a": 1, "b": 2}
    print("Key exists" if input("Key: ") in d else "Not exists")

elif choice == 31:
    d = {}
    k = input("Key: ")
    v = input("Value: ")
    d[k] = v
    print(d)

elif choice == 32:
    d = {"a": 10, "b": 20}
    print(sum(d.values()))

elif choice == 33:
    d = {"a": 2, "b": 3}
    result = 1
    for v in d.values():
        result *= v
    print(result)

elif choice == 34:
    n = int(input("N: "))
    d = {i: i*i for i in range(1, n+1)}
    print(d)

elif choice == 35:
    d1 = {"a": 1}
    d2 = {"b": 2}
    d1.update(d2)
    print(d1)

# ================= TUPLE =================

elif choice == 36:
    n = int(input("N: "))
    print([(i, i*i) for i in range(1, n+1)])

else:
    print("Invalid Choice")
