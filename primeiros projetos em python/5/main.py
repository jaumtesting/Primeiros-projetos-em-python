a:str = input("digite: ")

if a.isalpha():
    print("str detected")
else:
    if a.isdigit():
        print("Números detectectados")
    else:
        print("É UMA Mistura")
    