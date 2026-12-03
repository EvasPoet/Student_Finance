from datetime import datetime
from pathlib import Path
import os
import csv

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
    TotalMoney = readTotalMoney()
    with open("Values.txt", "w") as Values1:
        spendAmount = float(input("Enter the amount spent, in pounds and pence: "))
        AmountToWrite = TotalMoney - spendAmount
        Values1.write(str(AmountToWrite))
    print(f"Spend of £{spendAmount}0 logged. Total money remaining: £{AmountToWrite}0")

    StringToLog = "£" + str(spendAmount) + "0"
    log(StringToLog)
    return

def readTotalMoney():
    with open("Values.txt", "r") as Values:
        total_money = float(Values.read())
    return total_money


def ShowBudget():
    pass
def ShowStats():
    pass
def ManageValues():
    pass

def log(message):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("Spend_Log.txt", "a") as log_file:
        log_file.write(f"[{time}] " ": " f"{message}\n")

Menu()