import random as rnd
number=rnd.randint(1,100)
count=7
while count>0:
  guess=int(input("Enter your Guess:"))
  if(guess!=number):
    count=count-1;
    print(f'Wrong! {count} tries remaining!')
  elif (guess==number):
    print(f'{guess} is the answer!')
    break
  if(count==0):
    option=input("Press Enter to try again!")
    if(option==""):
      count=7
    else:
      print("XXXXXXXXXXXXXXXXXXXXX")
    