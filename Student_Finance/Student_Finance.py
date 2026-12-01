from datetime import datetime
from pathlib import Path
import os

def Menu():

    # print(os.listdir())

    print("Welcome to the finance management system!")
    print("1. Log spend")
    print("2. Show budget")
    print("3. Show stats")
    print("4. Manage values")
    print("5. Exit")
    choice = input()
    match choice:
        case "1":
            LogSpend()
            readTotalMoney()
        case "2":
            ShowBudget()
        case "3":
            ShowStats()
        case "4":
            ManageValues()
        case "5":
            exit()
        case _:
            print("Invalid choice. Please try again.")
            Menu()

# Values stores, in order, total money remaining, 

def LogSpend(): 
    # amount = float(input("Enter the amount spent, in pounds and pence: "))
    with open("Values.txt", "w") as Values1:
        Values1.write("1000.00")
    return

def readTotalMoney():
    file = open("Values.txt", "r")
    totalMoney = float(file.read())
    file.close()
    print(totalMoney)
    return totalMoney

def ShowBudget():
    pass

def ShowStats():
    pass
def ManageValues():
    pass

def log(message):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("Spend_Log.txt", "a") as log_file:
        log_file.write(f"[{time}], " ": " f"{message}\n")


Menu()