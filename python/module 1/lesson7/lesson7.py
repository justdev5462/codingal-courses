# identity operator checks if 2 variables or names refer to the same object stored in a memory
# bag1=["book"]
# bag2=["book"]
# bag3=bag1
# identity operator uses 'is' and 'is not' , is gives us true when both variable points to the same object, is not gives us true if they point to differnt objects
# print (bag1 == bag2)
# print (bag1 is bag2)
# print (bag1 is bag3)
# print (bag1 is not bag2)
# membership operator check wheather a value can be found inside a collection of items(list) it uses 'in' and 'not in'
# fruits=["apple","mango","banana"]
# word="hello"
# print ("mango" in fruits)
# print ("grapes" in fruits)
# print ("o" in word)
# print (bin(5))
# bitwise operator works directly on one bit at a time
# Write a program to show students’ grades by entering marks for five subjects, calculating the average, and checking the grade range using membership operators in and not in. For example, use in to check whether the average is in the range 91 to 100, 81 to 90, and so on, and use not in to validate marks outside the allowed range.
# Step 1: Take five marks as input, one per subject, using int(input()) for each.
# Step 2: Add all five marks together and divide by 5 to get the average, storing it in avg.
# Step 3: Create validRange = range(0, 101), which represents every whole number from 0 up to (but notincluding) 101.
# Step 4: Check avg not in validRange first - if the average somehow falls outside 0-100, print "Invalid Input!"immediately.
# Step 5: Otherwise, check avg in range(91, 101), avg in range(81, 91), and so on down to range(0, 21), printing the matching grade the moment one of these checks comes back True.
maths = int(input ("what did you get for maths?: "))
science = int(input ("what did you get for science?: "))
english = int(input ("what did you get for english?: "))
pe = int(input ("what did you get for pe?: "))
music = int(input ("what did you get for music?: "))
total = maths+science+english+pe+music
average= total / 5
print ("average: ",average)
validRange = range(0, 101)
if average not in validRange:
    print ("invalid input")
elif average in range (91,101):
    print ("your grade is A1")
elif average in range (81,91):
    print ("your grade is A2")
elif average in range (71,81):
    print ("your grade is B1")
elif average in range (61,71):
    print ("your grade is B2")
elif average in range (51,61):
    print ("your grade is C1")
elif average in range (41,51):
    print ("your grade is C2")
elif average in range (31,41):
    print ("your grade is D1")
elif average in range (21,31):
    print ("your grade is D2")
elif average in range (0,21):
    print ("your grade is E")