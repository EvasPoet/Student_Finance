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

# Values stores, in order, total money remaining
# Date of next income (DD/MM/YYYY), and amount of next income

def LogSpend(): 
    TotalMoney = readTotalMoney()
    NextIncomeTemp = readNextIncome()

    with open("Values.txt", "w") as Values1:
        spendAmount = float(input("Enter the amount spent, in pounds and pence: "))
        AmountToWrite = TotalMoney - spendAmount
        Values1.write(str(NextIncomeTemp))
        Values1.write(str(AmountToWrite))

    print(f"Spend of £{spendAmount}0 logged. Total money remaining: £{AmountToWrite}0")

    StringToLog = "£" + str(spendAmount) + "0"
    log(StringToLog)
    return


def ShowBudget():
    # This should:
    # calculate a budget given the days until next income
    # display to user

    date = []
    current = ""

    with open("Values.txt", "r") as Values:
        lines = Values.readlines()
        FileText = (lines[0])
    for char in FileText:
        if (char != '/'):
            current += char
        else:
            date.append(current)
            current = ""

    for number in date:
        print(number)

    pass

def ShowStats():
    pass

def ManageValues():
    pass

def log(message):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("Spend_Log.txt", "a") as log_file:
        log_file.write(f"[{time}] " ": " f"{message}\n")

def readTotalMoney():
    with open("Values.txt", "r") as Values:

        lines = Values.readlines()
        total_money = float(lines[1])
    return total_money

def readNextIncome(): #reads the next income so it can be rewritten again in the other function. DOES NOT make it usable for the program
    with open("Values.txt", "r") as Values:
        lines = Values.readlines()
        NextIncome = lines[0]
    return NextIncome

Menu()