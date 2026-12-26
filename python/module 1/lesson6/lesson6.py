# # if elif else statments: it lets python choode between 2 or more outcomes
# if 5>3:
#     print ("5 is greater than 3")
# elif 5<3:
#     print ("5 is smaller than 3")
# else:
#     print ("i domt know")
# logical opeerators: checks 2 or more operands and returns true or false
# 3logical operators ; and,or,not
# and- joins 2 conditions together, both conditions must be true for the wole expession to be true eg.
# hwdone= True
# roomclean= False
# if hwdone and (not roomclean):
#     print ("you get to have fun now")
# else:
#     print ("not yet")
# or: one condition for the whole expression to be true
# not: flips the answer, true becomes false and false becomes true
# A Python program that asks the user three questions. It classifies the day using if-elif-else. It uses AND to check sunny weather and homework done together. It uses OR to check rainy or cloudy weather. It uses NOT to catch homework not done. It combines all three operators to print the best plan for the day.
day = input ("what day is it?: ").lower()
weather = input ("whats the weather like (sunny,rainy or cloudy?)?: ").lower()
hwdone = input ("did you finish your homework(yes or no)?: ").lower()
if day == "sunday"or day == "saturday":
    print ("its a weekend!")
elif day == "monday" or day == "tuesday" or day == "wednesday" or day == "thursday" or day == "friday":
    print ("its a weekday")
else:
    print ("day not recognized, check the spelling")
if weather == "sunny" and hwdone == "yes":
    print("enjoy nature")
if weather == "rainy"or weather == "cloudy":
    print ("pack an umbrella")
if not (hwdone == "yes"):
    print ("hw not done yet, finish it before going out")
if weather == "sunny" and not (hwdone == "yes"):
    print ("the weather is nice finish hw to go outside")
elif weather == "sunny"and hwdone == "yes" and not (day == "saturday"or day == "sunday"):
    print ("all set for school")
elif (day == "saturday"or day == "sunday")and weather == "sunny":
    print ("best plan head outside and have fun")
else:
    print ("take one step at a time")