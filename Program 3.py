#Code to verify the greatest number of the 3 numbers
a = int (input( "Enter 1st number: "))
b = int (input( "Enter 2nd number: "))
c = int (input( "Enter 3rd number: "))
if (a>b) and (a>c) :
    print (a, "is the largest number")
elif (b>a) and (b>c) :
    print (b, "is the largest number")
elif (c>a) and (c>b) :
    print (c, "is the largest number")
else:
    print ("All numbers are equal")
