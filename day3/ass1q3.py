num=int(input("enter 4 digit number:"))
n1=num//1000
n2=(num//100)%10
n3=(num//10)%10
n4=num%10
print(" face values",n1 ,n2 ,n3 ,n4 )
a=n1*1000
b=n2*100
c=n3*10
d=n4*1
print("place value",a,"+",b,"+",c,"+",d)
reverse=n4*1000+n3*100+n2*10+n1
print("reverse order",reverse)