L=[4,5,1,2,9,7,10,8]
print("Original list:",L)
court=0
for i in L:
    court+=i
    avg=court/len(L)
    print("sum=",court)
    print("avarage=",avg)
L.sort()
print("smallest element is:",L[0])
print("Largest element is:",L[-1])
