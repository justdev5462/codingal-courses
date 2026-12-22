# indentation:mens adding blank spaces at the begining if the ine to show that it belongs inside a block of code.
# conditional statements: a decisionthat python makes by checking whether something is true or false, cooses exactlly which block of code to run next 
#  if statements: it runs a block of code only when its condtition is true and simply skipd the entire block when the condition turns out ti be false
# if else statments: it lets python choose between 2 differnt blocks of cu=ode, runningthe first block when the condition is true and the seconds when its false
# coconuts=10
# if coconuts < 5:
#     print ("not enough coconuts")
# else:
#     print ("you have enough coconuts")
temp= int (input ("whats the temoerature: "))
rain= input ("is it raining (yes or no): ").lower()
wind= int (input ("whats the wind speed: "))
puddles= input ("are there puddles on the street (yes or no): ").lower()
if temp < 15:
    print ("its cold today wear a jacket")
else:
    print ("its warm today wear a shirt")
if rain == "yes":
    print ("bring an umbrella")
if wind > 30:
    print ("its windy today bring or wear a windbreaker.")
else:
    print ("its calm today no windbreaker needed.")
if puddles == "yes":
    print ("the ground is wet wear boots")
else:
    print ("the ground is dry you can wear sneakers")