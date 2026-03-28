a=[1,4,2,7,3,6,5,9,8,3,7,5,0]
last=a[-1]
for i in range(len(a)-1,0,-1):
    a[i]=a[i-1]
a[0]=last
print(f"rotated array is {a}")