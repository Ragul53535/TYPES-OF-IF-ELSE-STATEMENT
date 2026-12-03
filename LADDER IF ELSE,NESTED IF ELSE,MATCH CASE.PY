#LADDER IF ELSE:

runs = int(input("enter your scores: "))
if runs >=90 and runs <=100:
    print("great player")
elif runs >=80 and runs <90:
    print("good player")
elif runs >=70 and runs <=80:
    print("average player")
elif runs >=60 and runs <=70:
    print("below the average player")
elif runs >=50 and runs <=60:
    print("poor player")
else:
    print("not qualified for next match squad")
    
    
#nested if else:

prize1 = (input("enter your prize:"))
if prize1 == "gold":
    print("your are the winner of the match")
    
    prize2 = (input("enter your prize:"))
    if prize2 == "silver":
        print("you are the runner up of the match")
    else:
        print("you are the 3rd place sry only first two places are qualified for the olympics")
else:
    print("you are not qualified for the next match keep practicing")
    
    
    
#match case:

cost = float(input("enter your cost:"))
match cost:
    case 100.2:
        print("you have to pay 100.2")
    case 200.5:
        print("you have to pay 200.5")
    case 300.7:
        print("you have to pay 300.7")
    case 400.9:
        print("you have to pay 400.9")
    case 500.1:
        print("you have to pay 500.1")
    case _:
        print("INCORRECT COST PLS CHECK THE COST AGAIN THEN ENTER THE CORRECT COST")
        

