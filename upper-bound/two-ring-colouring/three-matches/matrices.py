from itertools import combinations, product

def matrices():
    for m in product(range(4), repeat=4):
        if sum(m)!=3 or m < (m[3],m[1],m[2],m[0]):
            continue
        if min(m[0]+m[1],m[2]+m[3],m[0]+m[2],m[1]+m[3])>0:
            yield m

def build(m):
    E = set(combinations(range(10),2)) - {(0,1),(1,2),(2,3)}
    E.update(combinations([4,5,6,7,8,10,11,12],2))
    for k,v in enumerate([i for i,c in enumerate(m) for _ in range(c)]):
        E.update([(v//2,10+k),(2+v%2,10+k)])
    return E
