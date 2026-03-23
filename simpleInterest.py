def simpleinterest(p,r,t):
  si=p*r*t/100
  return si

p=int(input("enter 1st no"))
r=int(input("enter 2nd no"))
t=int(input("enter 3nd no"))
s=simpleinterest(p,r,t)
print("simple interest",s)
