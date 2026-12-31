# nested condition statements: placimg multiple if elif or else in one if
# A Python program that prints a welcome banner. It asks you to pick a vehicle — Bike or Car. It uses a nested if-else inside each branch to ask for a specific model. It prints the name, top speed or seats, and best use case for the chosen model. It handles invalid input with an else at the outer level. It closes with a goodbye message.
print ("welcome to ride builder!")
print ("select a vehicle:","\noption1: Car","\noption2: Bike")
vehicle= int(input("1 or 2 : "))
if vehicle == 1:
    print ("choose your model:","\noption1:Sedan","\noption2:SUV")
    modelcar=int(input("1 or 2 : "))
    if modelcar==1:
        print("you picked Sedan, it has 4 or 5 seats, its best for day to day travel.")
    else:
        print ("you picked SUV, it has 8 seats, its best for offroading.")
elif vehicle ==2:
    print ("choose your model:","\noption1:electric bike","\noption2:Gas bike")
    modelbike=int(input("1 or 2 : "))
    if modelbike==1:
        print("you picked an electric bike, it goes 35km/h, it is best for daily commute")
    else:
        print ("you picked Gas bike, it goes 80km/h, its best for offroading")
else:
    print("invalid option, choose 1 or 2")
print ("goodbye,enjoy your ride")