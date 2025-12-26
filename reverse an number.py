def name(n):
    out=0
    while n>0:
        rem=n%10
        out=out*10+rem
        n=n//10
    print(out)
n=int(input("enter any number:"))
name(n)