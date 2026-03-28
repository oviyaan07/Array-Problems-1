def reverse(a,asize,n):
    temp=0
    while(temp<asize):
        start=temp
        end=min(temp+n-1,asize-1)
        while(start>end):
            a[start],a[end]=a[end],a[start]
            start=start+1
            end=end-1
        temp=temp+n
a=[2,6,7,4,8,1,3,5,9]
n=2
asize=len(a)
for i in range(0,asize):
    print(a[i],end=" ")