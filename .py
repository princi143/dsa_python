def count(int l,int h):
        l=3
        c=0
        h=9
        for i in range(l,h+1):
             if i%2!=0:
                c+=1
             else:
                 pass
        return c
print(count(l,h))
