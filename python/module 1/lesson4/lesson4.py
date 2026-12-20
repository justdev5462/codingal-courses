#operators: special symbols in python that tells the computer to perform special actions on 1 or more value, the value that the operator works on is known as operands. There are 4 types of operators, arithmetic,comparison,assignment,logical
#arithmetic: perform standard mathematic calculation.   +, - ,/ ,* ,** ,//floor division: gives you quotient ,  % modulos: gives you remainder
# comparison: compare 2 value and is always 1 of 2 results which is true or false.   ==checks if 2 values are equal or not, !=checks if 2 values are not equal, >,<,>=,<=
# assignment: stores values into variables or update the values already stored: =storing a value, +=add the value and updates it, -=, /=, *=, **=, %=, //=
# A Python program that tracks a farmer's harvest across 5 fields. You will calculate the total and average yield, pack the harvest into 25 kg bags, find the leftover grain, compare this year's harvest with last year's, and update the total with a bonus crop and seed reserve.
field1=80
field2=120
field3=65
field4=150
field5=95
total= field1 + field2 + field3 + field4 + field5
print ("the total harvest is ",total)
average= total / 5
print ("average per field is ",average)
quantitybags= total // 25
leftover= total % 25
lastyear=350
print ("last year you got ",lastyear)
if total == lastyear:
    print ("You got same as last year.")
elif total >= lastyear:
    print ("better than last year.")
else:
    print ("not as good as last year.")
total+=50
print ("after bonus crop ",total)
total -= 20
print ("after seed reserve ",total)
quantitybags=total // 25
print ("final bags packed ",quantitybags)