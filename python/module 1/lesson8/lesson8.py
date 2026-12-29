# pemdas: p-parentheses e-exponents m-multiplicaton d-division a-addition s-substaction
# number=int(input ("choose a number : ")) 
# Write a program to understand how the operator precedence works
v=7
w=3
x=21
y=13
ans = (v + w)*x/ y
print (ans)
# Write to check a number is divisible by another number.
n1= int(input("choose a number: "))
n2= int(input("choose another number: "))
if n1%n2 == 0:
    print ("it is competely divisible")
else:
    print("it is completely not divisible")
# The mean of 40 numbers is 38. Later on, I detected that I misread the number 56 as 36. Find the correct mean of given numbers.
totalnumbers=40
wrongmean=38
misreadnumber=36
correctnumber=56
wrongtotal=wrongmean*totalnumbers
correcttotal=wrongtotal-misreadnumber+correctnumber
correctmean=correcttotal/totalnumbers
print ("wrong total: ",wrongtotal)
print ("correct total: ", correcttotal)
print ("correct mean: ", correctmean)
# Three cyclists are riding at the speed of 10,20,30 km/h. find the average and compare which cyclist is riding slower than the average speed?
c1=10
c2=20
c3=30
averagespeed= (c1+c2+c3)/3
if c1 <averagespeed:
    print ("cyclist1 is going slower than the average")
elif c2 <averagespeed:
    print ("cyclist 1 and 2 are going slower than the average")
elif c3 <averagespeed:
    print ("all cyclist are going slower than the average")
else:
    print ("none cyclist are going slower than the average")