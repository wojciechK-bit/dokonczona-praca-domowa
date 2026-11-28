
def czy_to_jest_trojkat(a:float,b:float,c:float)->bool:
    x=[a,b,c]
    x.sort()
    a,b,c=x
    if a+b>c:
        return True
    return False
def czy_to_jest_tr_prostokatny(a:float,b:float,c:float)->bool:
    x=[a,b,c]
    x.sort()
    a,b,c=x
    if a**2+b**2==c**2:
        return True
    return False   
def czy_to_tr_rownoboczny(a:float,b:float,c:float)->bool:
    if a==b and b==c and a==c:
        return True
    return False
def czy_to_jeast_tr_rownoramienny(a:float,b:float,c:float)->bool:
    x=[a,b,c]
    a,b,c==x
    if a>b and a>c and b==c:
        return True
    return False
def jakie_to_warunki_tr()->None:
    print("a---czy_to_jeast_trojkat")
    print("b---czy_to_jest_tr_prostokatny")
    print("c--czy_to_tr_rownoboczny")
    print("d--czy_to_jeast_tr_rownoramienny")
    print("q---EXIT")

def legenda_warrunkow_tr()->None:
    while True: 
        jakie_to_warunki_tr()
        inp=input().lower().strip()
        if inp=="q":
            print("exit")
            break
        elif inp=="a":
            a=float(input("a="))
            b=float(input("b="))
            c=float(input("c="))
            print(f"dla {a} {b} {c} czy_to_jest_trojkat={czy_to_jest_trojkat(a,b,c)} ")
        elif inp=="b":
            a=float(input("a="))
            b=float(input("b="))
            c=float(input("c="))
            print(f"dla {a} {b} {c} czy_to_jest_tr_prostokatny={czy_to_jest_tr_prostokatny(a,b,c)} ")
        elif inp=="c":
            a=float(input("a="))
            b=float(input("b="))
            c=float(input("c="))
            print(f"dla {a} {b} {c} czy_to_tr_rownoboczny={czy_to_tr_rownoboczny(a,b,c)} ")
        elif inp=="d":
            a=float(input("a="))
            b=float(input("b="))
            c=float(input("c="))
            print(f"dla {a} {b} {c} czy_to_jeast_tr_rownoramienny={czy_to_jeast_tr_rownoramienny(a,b,c)} ")

def warunki()->None:
    while True:
        print("a--warunki_tr")
        print("q--EXIT")
        inp=input().lower().strip()
        if inp=="a":
            print("warunki_tr")
        elif inp=="q":
            print("EXIT")
            break

                                