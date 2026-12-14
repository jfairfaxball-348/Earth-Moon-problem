def triangulation(level):
    top = 0
    bottom = 11
    faces = []
    for i in range(5):
        a,b = 1+i,1+(i+1)%5
        c,d = 6+i,6+(i+1)%5
        faces.extend([(top,a,b),(a,b,c),(c,d,b),(bottom,c,d)])
    n=12
    for _ in range(level):
        mid, smaller={},[]
        for a,b,c in faces:
            def bisect(x,y):
                return mid.setdefault(tuple(sorted((x,y))),n+len(mid))
            u,v,w=bisect(a,b),bisect(b,c),bisect(a,c)
            smaller.extend([(a,u,w),(b,v,u),(c,w,v),(u,v,w)])
        n+=len(mid)
        faces=smaller
    adj=[set() for _ in range(n)]
    for a,b,c in faces:
        adj[a].update((b,c))
        adj[b].update((a,c))
        adj[c].update((a,b))
    return adj
