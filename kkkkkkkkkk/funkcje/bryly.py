from math import pi
def pp_szescianu(a:float)->float:
    return 6*a**2

def pp_prostopadloscianu(a:float,b:float,c:float)->float:
    return 2*a*b+2*a*c+2*b*c

def pp_graniastoslipa(Pp:float,Pb:float)->float:
    return 2*Pp+Pb

def pp_ostroslupa(Pp:float,Pb:float)->float:
    return Pp+Pb

def pp_walca(r:float,h:float)->float:
    return 2*pi*r**2+2*pi*h

def pp_stozka(r:float,i:float)->float:
    return pi*r**2+pi*r*i

def pp_kuli(r:float)->float:
    return 4*pi*r**2  

def legenda_pp()->None:
    print("a---pp_szescianu")
    print("b----pp_prostopadloscianu")
    print("c---pp_graniastoslipa")
    print("d---pp_ostroslupa")
    print("e--- pp_walca")
    print("f---pp_stozka")
    print("g---pp_kuli")
    print("q---EXIT")

def jakie_pp()->None:
    while True:
        legenda_pp()
        inp = input().lower().strip()
        if inp == "q":
            print("Exsit")
            break
        elif inp == "a":
            a=float(input("a="))
            print(f"dla{a} pp_szescianu={pp_szescianu(a)} ")
        elif inp=="b":
            a=float(input("a="))
            b=float(input("b="))
            c=float(input("c="))
            print(f"dla{a} {b} {c} pp_prostopadloscianu={pp_prostopadloscianu(a,b,c)}")
        elif inp=="c":
            Pp=float(input("Pp="))
            Pb=float(input("Pb="))
            print(f"dla {Pp} {Pb} pp_graniastoslipa={pp_graniastoslipa(Pp,Pb)}")
        elif inp=="d":
            Pp=float(input("Pp="))
            Pb=float(input("Pb="))
            print(f"dla {Pp} {Pb} pp_ostroslupa={pp_ostroslupa(Pp,Pb)}")
        elif inp=="e":
            r=float(input("r="))
            h=float(input("h="))
            print(f"dla {h} {r} pp_walca={pp_walca(h,r)}")
        elif inp=="f":
            r=float(input("r="))
            i=float(input("i="))
            print(f"dla {h} {i} pp_stozka={pp_stozka(i,r)}")
        elif inp=="g":
            r=float(input("r="))
            print(f"dla {r} pp_kuli={pp_kuli(r)}")
# ---------------------------------------------------------------
def objeatosc_szescianu(a:float)->float:
    return a**3
def objeatosc_prostopadloscianu(a:float,b:float,c:float)->float:
    return a*b*c
def objeatosc_graniastosliupa(pp:float,h:float)->float:
    return pp*h
def objeatosc_ostroslupa(pp:float,h:float)->float:
    return pp*h/3
def objetosc_walca(r:float,h:float)->float:
    return pi*r**2*h
def objetosc_storzka(r:float,h:float)->float:
    return pi*r**2*h/3
def objetosc_kuli(r:float)->float:
    return 4*pi*r**3/3
def jakie_objetosci()->None:
    print("a--objeatosc_szescianu")
    print("b---objeatosc_prostopadloscianu")
    print("c--objeatosc_graniastosliupa")
    print("d--objeatosc_ostroslupa")
    print("e--objeatosc_walca")
    print("f---objetosc_storzka")
    print("g---objetosc_kuli")
    print("q---Exit")
def legenda_objetosci()->None:
    while True:
        jakie_objetosci()
        inp = input().lower().strip()
        if inp =="E":
            print("Exit")
            break
        elif inp=="a":
            a=float(input("a="))
            print(f"dla {a} objeatosc_szescianu={objeatosc_szescianu(a)} ")
        elif inp=="b":
            a=float(input("a="))
            b=float(input("b="))
            c=float(input("c="))
            print(f"dla {a} {b} {c} objeatosc_prostopadloscianu={objeatosc_prostopadloscianu(a,b,c)} ")
        elif inp=="c":
            h=float(input("h="))
            pp=float(input("pp="))
            print(f"dla {pp} {h} objeatosc_graniastosliupa={objeatosc_graniastosliupa(pp,h)}")
        elif inp=="d":
            h=float(input("h="))
            pp=float(input("pp="))
            print(f"dla {pp} {h} objeatosc_ostroslupa={objeatosc_ostroslupa(pp,h)}")
        elif inp=="e":
            r=float(input("r="))
            h=float(input("h="))
            print(f"dla {h} {r} objetosc_walca={objetosc_walca(h,r)}")
        elif inp=="f":
            r=float(input("r="))
            h=float(input("h="))
            print(f"dla {h} {r} objetosc_storzka={objetosc_storzka(h,r)}")
        elif inp=="g":
            r=float(input("r="))
            print(f"dla {r} objetosc_kuli={objetosc_kuli(r)}")
# --------------------------------------------------------------
def bryly()->None:
    while True:
        print("a -- pp bryl")
        print("b -- objeatosc bryl")
        print("q -- Exsit ")
        inp = input().lower().strip()
        if inp == "a":
            jakie_pp()
        elif inp == "b":
            legenda_objetosci()
        elif inp == "q":
            print("Exsit")
            break


