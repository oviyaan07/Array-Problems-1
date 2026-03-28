a=[3,5,9,2,6,8,4]
leaders=[]
maxfromright=a[-1]
leaders.append(maxfromright)
for i in range(len(a)-1,-1,-1):
    if a[i]>maxfromright:
        leaders.append(a[i])
        maxfromright=a[i]
leaders.reverse()
print(f"leasders in array is {leaders}")