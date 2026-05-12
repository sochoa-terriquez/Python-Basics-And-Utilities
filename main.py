#Variable
#USD to NRS
#Conversison app
#$1 = 144 NRS

Amount = input("What USD amount do you want to convert to NRS : ")
TotalConversion = float(Amount)*144
#print("The total amount in NRS would be " + str(TotalConversion)  )
print(f"The total amount in NRS would be {TotalConversion}")

#Len function in Python
welcome = "Hope you are enjoying our tutorial!"
print("The length of the string is :",len(welcome))

vegetables = ["cabbage", "spinach", "potato"]
print(len(vegetables))


#IF, elif, and else function
a = 30
b = 200
if b>a:
    print("b is greater than a")


#a loan application:
# if high income give loan.
#or give loan if the person has high creditscore or a guarantor

high_income = False
has_guarantor = True
has_high_CreditScore = False

if high_income:
    print("Eligible for loan because of high income")
elif has_guarantor or has_high_CreditScore:
    print("Eligible for loan because of guarantor or creditscore")
else:
    print("Not eligible for loan")


#Weight Conversion app.
#1 Lbs is 0.45 Kgs.

weight = input("What is your weight?")
unit = input("Was the weight you typed above in Lbs or Kgs?")
if unit.lower() == "lbs":   #if unit.upper() == "LBS"
    ConvertedWeight = float(weight)*0.45
    print("Your weight in Kgs " + str(ConvertedWeight))

else:
    ConvertedWeight = float(weight) / 0.45
    print("Your weight in lbs " + str(ConvertedWeight))


#SAT Score
# if someone's SAT score is 500 and less, we give a statement called your score is low
#if 501-1200, your score is okay
# if 1201 and above, your score is good


name = input("What is your name?")
score = input("What is your SAT score?")

if int(score)<0 or int(score)>1600:
    print("Invalid SAT score")
elif int(score)<=500:
    print(name + "your score is low")
elif int(score)<=1200: #elif score>=501 and score<=1200:
    print(name + "your score is okay")
else:
    print(name + "your score is good")

#We are now learning about library.
#we are creating a QR Code
#Install two libraries PILlow and QRCode

import qrcode
from PIL import Image
data = "https://www.youtube.com/watch?v=V9PVRfjEBTI&list=RDV9PVRfjEBTI&start_radio=1"
qr =qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)
qr.add_data(data)
qr.make(fit=True)

apple = qr.make_image(
    fill_color="red",
    back_color="white"
)

apple.save("secondQR.jgp")
apple = Image.open("secondQR.jgp")
apple.show()


Password = "admin123"
guess_count = 0
guess_limit = 4

while guess_count < guess_limit:
    guess = input("Input your Password: ")
    if guess == Password:
        print("Your Password is correct! You can continue your work")     # when the trial is correct, this is printed
        break     # Allows us to break the while loop
    else:
        guess_count = guess_count + 1  # Equivalent to guess_count = + 1
        attempts_left = guess_limit - guess_count

        if attempts_left > 0:
            print(f"Incorrect password. {attempts_left} attempt(s) remaining.")
            print ("Incorrect password.", attempts_left, "attempts remaining")
        else:
            print("Sorry, too many failed attempts")




