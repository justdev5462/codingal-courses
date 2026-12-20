team1 = 80
team2 = 110
team3 = 95
team4 = 130
team5 = 60
total = team1 + team2 + team3 + team4 + team5
print ("the total is ",total)
average = total / 5
print ("the average per team is ",average)
stars_per_point = 2
stars = total * stars_per_point
print("Total stars awarded is ", stars)
boxes = stars // 25
print("Amount of full boxes packed are ", boxes)
leftover = stars % 25
print("Leftover stars are ", leftover)
lastweek = 230
if total == lastweek:
    print ("You got same as last week.")
elif total >= lastweek:
    print ("better than last week.")
else:
    print ("not as good as last week.")
total += 20
print("After bonus points :", total)
total -= 15
print("After calculated missed stars :", total)
stars = total * stars_per_point
boxes = stars // 25
print ("Final stars total :",total)
print("Final boxes packed :", boxes)
