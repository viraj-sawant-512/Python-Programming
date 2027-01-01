#Code for traffic signal light
#Concept: Conditional Statements
light = input("Enter traffic signal light (in small letters): ")
if (light == "red"):
    print("Stop")
elif (light == "yellow"):
    print("Ready")
elif (light == "green"):
    print("Go")
else:
    print("Invalid input")
