# data type: it tells python what kind of value is stored in a variable
# 4 datatypes: 1-integer:holds all whole numbers.  2-string:anything inside "" is a string it can be alphabets or numbers.   3-float: decimal numbers;positve, negitive   4-boolean: holds 2 values True and False
# we use type () command to check and display which datatype the value belongs to.
#typecasting : method to change one datatype into another. eg: coverting number into text and vice versa
# age = 12
# print (type(age))
# name = "devansh"
# print (type(name))
# answer = 5.2
# print (type(answer))
# answer2 = True
# print (type(answer2))
# a=5.4 
# b=int (a)
# print (b)
# bday = int (input ("when is your bday? : "))
# print (type(bday))
# user input gives repose as a string
#indexing: indexing tells where each character sits in its own position eg.
# fruit = "mango"
# print (fruit[-1])
#slicing :picking out a group of alphabets from a word
#concatenation : joining 2 or more seperate strings together so they become 1 string using +
# Step 1: Type in a real name and a favorite gadget when asked.
# Step 2: Store the agent's number, speed rating, mission count, height, and active status.
# Step 3: Print each stored value along with its data type.
# Step 4: Typecast the numbers and the true/false value into text.
# Step 5: Slice the name to build a secret code name.
# p 6: Join everything together and print the final secret agent badge.
name=input("Enter your full name:")
fav_gadget=input("Welcome "+(name)+" enter your favorite gadget: ")
agent_number= str("123")
speed_rating= str("9")
mission_count= str("73")
height= str("201cm")
status=input ("Status:")
codename=(name[0:3]+name[-1])
print ("Code name: "+name[0:3]+name[-1])
print ("\n code name: "+codename+"\n agent number: "+agent_number+"\n speed rating: "+speed_rating+"\n mission count: "+mission_count+"\n status: "+status)