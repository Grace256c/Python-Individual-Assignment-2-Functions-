def salary():
    gross = 3000000
    return gross

#def salary(): It defines the function named salary. please note that a function is a reusable block of code.
#gross = 3000000 This is a variable called gross, it is created and assigned the value of 3000000.
#return gross. This tells the computer to send back the value of gross wherever the function is called. Functions use return to communicate results.

def tax():
    return salary() * 0.3

#line 10 gets salary and calculates 30% of it which is the tax.

def net_pay():
    return salary() - tax()
# This function calculates net pay 
# Line 15 subtracts tax from salary and gives us the balance which is net pay.

print("Net Pay is:", net_pay())
# This gives us the final net pay.
