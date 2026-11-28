#arbitary keyword argument list fun:-
def product(**p):
    print(type(p))
    print(p)

product(code=1,name="cpu")
