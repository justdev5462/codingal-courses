hwtime= int(input ("enter your homework time in minutes."))
if hwtime > 60:
    plan = ("start homework now")
    print ("Thats a long homework session")
else:
    plan= ("finish homework quickly")
    print ("that is a short homework session")
freetime= input ("Is there free time after homework? (yes/no)")
if freetime == ("yes"):
    print ("go do a fun hobby")
else:
    print ("")
print("DAILY PLAN")
print ("homework minutes: ", hwtime)
print ("plan: ", plan)
print ("freetime: ", freetime)