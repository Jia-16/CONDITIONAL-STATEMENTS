hwTime = int(input("What is the homework time? "))

if hwTime > 60:
    print("This is bad. You need to start your homework right NOW. NO PROCRASTINATING!!")
else:
    print("You'll be fine, just get it done. It's my advice to you.")

freeTime = input("Hey, do you have any free time after you finish your studies. I have some plans. (yes/no)")
if freeTime == "yes":
    print("That's good, pick a hobby to do in the meantime.")
else:
    print()

print("=====DAILY PLAN=====")
print("Homework time: ",hwTime)
print("Do you have any freetime after the completion of homework? ",freeTime)