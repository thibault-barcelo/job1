a = float(input("quelle est la longueur de a ="))
b = float(input("quelle est la longueur de b ="))
c = float(input("quelle est la longueur de c ="))
if a + b > c and b + c > a and a + c > b:
    print (f"c'est possible")
    if ((a == b) or (a == c) or (b == c)) and \
        ((a**a + b**b == c*c) or (a**a + c**c == b**b) or (b**b + c**c == a**a)):
        print (f"Ce triangle est rectange et isocèle")
    elif a == b == c:
        print (f"Ce triangle est equilatéral")
    elif a == b or a == c or b == c:
        print (f"Ce triangle est isocèle")
    elif a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a:
        print (f"Ce triangle est rectangle")
    else:
        print (f"il est quelconque")
else :
    print (f"pas possible nan nan")