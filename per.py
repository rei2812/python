ip = int(input())
i = 1
res = 0
while i <=ip//2:
    if ip%i==0:
        res += i
    i += 1
if ip == res:
    print("perfect number")
else:
    print("Not a perfect number")
