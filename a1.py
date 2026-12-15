temperature= int(input("Enter today's temperature in Celcius:  "))

if temperature < 20:
    outfit = "jacket"
    print("Brrr! It's chilly out there" )
    print("Please wear a jacket out in that cold, don't want you getting sick!", outfit)
else:
    outfit = "t-shirt"
    print("Ahhh, quite nice the warmth dontchu' think? ")
    print("Wear that", outfit, " you have from last Christmas, you need to put it into use")

isRaining = input("Is it raining today? (yes/no)").lower()

if isRaining.lower().startswith("y"):
    print("Make sure to bring an umbrella with ya! You're gonna get soaked!")

windSpeed = int(input("Enter the wind speed in your area in the units of km/h: "))

if windSpeed > 30:
    needWindBreaker = "yes"
    print("Woah! You REALLY need to wear that windbreaker you've got over that", outfit, " poor you!")

else:
    needWindBreaker = "no"
    print("Dang! you have it good. No need for the windbreaker over the", outfit, ", my friend. You won't fly away this time!")

hasPuddles = input("Are there any puddles? (yes/no)").lower()
if hasPuddles.lower().startwith("y"):
    shoes = "boots"
    print("Oh wow! I guess it was pouring down earlier,")
    print("It's best you chuck on those", shoes, " so your socks don't get wet, I know you hate that feeling.")
else:
    shoes = "sneakers"
    print("What are you worrying about? Boots? NOT NEEDED! You are puddle-free, so you really don't need those bulky shoes. I know you want to 'just in case' but trust me you don't need it")
    print("Just go and put your", shoes, " on and stop fussing!")

print("")
print("Weather check successfully completed!")

print("=============== WEATHER OUTFIT PICKER ===============")
print("Tempreature:", temperature)
print("Outfit Chosen:", outfit)
print("Raining:", isRaining)
print("Wind Breaker needed?:", needWindBreaker)
print("Shoes chosen:", shoes)
print("====================================================")