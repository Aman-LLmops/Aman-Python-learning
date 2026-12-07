import random

item_list = ["Rock","Paper","Scisorrs"]
user_choice = input("enter your move : ")
computer_choice = random.choice(item_list)

print(f"User choice is = {user_choice}"),print(f"Computer choice is = {computer_choice}")

if(user_choice == computer_choice):
    print("both have a same choice so : Match Tie!")

elif(user_choice == "Rock"):
    if(computer_choice == "Paper"):
        print("Paper cover the Rock = Computer Win!")
    else:
        print("Rock smashes the scisorrs = User Win!")

elif(user_choice == "Paper"):
    if(computer_choice == "Scisorrs"):
        print("Scisorrs cuts the Paper = Computer Win!")
    else:
        print("Paper cover the Rock = User Win!")

elif(user_choice == "Scisorrs"):
    if(computer_choice == "Rock"):
        print("Rock smashes the Scisorrs = Computer Win!")
    else:
        print("Sciorrs cuts the paper = User Win!")
    