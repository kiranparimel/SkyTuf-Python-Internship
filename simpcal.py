print("""
+ Addition 
- substraction 
* multiplication
/ divion
% modulo
// floor divion
** components""")
x=eval(input("first no : "))
y=eval(input("second no : "))
opr=input("enter opration :")
if opr=="+":
    print("addtion is=",x+y)
elif opr=="-":
    print("substraction is=",x-y)
elif opr=="*":
    print("multiplication is=",x*y)
elif opr=="/":
    print("divion is=",x/y)
elif opr=="%":
    print("modulo is=",x%y)
elif opr=="//":
    print("floor divion is=",x//y)
elif opr=="**":
    print("component is=",x**y)
else:
    print("invalid opration")