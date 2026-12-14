from sys import stdout
from time import sleep
from os import stat
from pathlib import Path

def printSlow(str: str):
    '''Prints character by character, input must be a string'''
    for char in str:
        sleep(.04)
        stdout.write(char)
        stdout.flush()
#   Test by a simple sentence, should be printed character by character
#printSlow('Lorem ipsum dolor sit amet consectetur adipisicing elit.')

def ensure_storage(path: str) -> None:
    """Ensure parent folder and file exist before reading or writing."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    if not file_path.exists():
        file_path.touch()
        printSlow('Error 2!\n')
        print('File did not exist,')
        print(f"Created file: {file_path}")
#   Test by calling function with a path that does not exist, should create the file and print message
#done through mainMenu()

def clearFile(path: str):
    """Clears the contents of the file at the given path."""
    printSlow('Are you sure you want to clear all present requests?\n')
    print('This action cannot be undone.')
    response = input('(Y/N): ').strip().lower()
    if response == 'y':
        printSlow('Clearing file...\n')
        with open(path, 'w') as f:
            f.write('')
    else:
        printSlow('File not cleared.\n')
#   Test by calling function with a path that has contents, should clear the file if user inputs 'Y' or 'y', otherwise should not clear the file
#clearFile('santas/presents.txt')

def storeRequests(path: str):    
    '''this is how elf is being allowed to do enter the childs details.'''
    #recieving the childs details and inputting them into the program 
    name = input("Enter the childs name: ").strip()
    while True:
        age = input("Enter the childs age: ").strip()
        if age.isdigit():                  #checking if the users inputs are integers
            age = int(age)
            break
        else:
            print('Please enter age as a number!')
    requested_p = input("Enter the child's requested present: ").strip()
    country = input("Enter the childs nationality: ").strip()
    with open(path, 'a') as f:
        f.write(f'{name.lower()}, {age}, {requested_p.lower()}, {country.lower()}, requested\n') #writing each request from the elf into a file
        printSlow("Request has been successfully saved.\n")
#   Test by inputting values in called function, should write to file path given in expected format
#recordRequests('santas/presents.txt')

def displayRequests(path: str):
    '''visually show full present record from input path'''
    #below is check for if file has contents
    if stat(path).st_size == 0:
        return 0
    with open(path) as f:
        presents = f.read().splitlines()
    printSlow('='*12)
    printSlow('   CHRISTMAS PRESENTS   ')
    printSlow('='*12)
    print('\n')
    for present in presents:
        present = present.split(',')
        name, age, requested_p, country, status = present
        print(f'Child: {name}')
        print(f'Age: {age}')
        print(f'Present: {requested_p}')
        print(f'Country: {country}')
        print(f'Status: {status}\n')
        printSlow('-'*(12+12+24))
        print('\n')
#   Test by inputting data with storeRequests(), displayRequests should show all that information formatted correctly
#storeRequests('santas/presents.txt')
#displayRequests('santas/presents.txt')

def searchForChild(path: str, useCase: int = 0, preGiven: str = None):
    """Searches for presents by child name given."""
    if stat(path).st_size == 0:
        return 0
    search_for_name = preGiven if preGiven is not None else input("Enter the name of the child: ").strip().lower()
    with open(path, encoding="utf-8") as f:
        presents = [line.strip() for line in f.read().splitlines() if line.strip()]
    matching_presents = []
    for line in presents:
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 5:
            continue
        if parts[0].lower() == search_for_name:
            matching_presents.append(parts)
    if not matching_presents:
        return 1
    for idx, present in enumerate(matching_presents, start=1):
        printSlow(f"{idx}. {present[2]} - {present[4]}\n")
    if useCase == 0:
        return None
    count = len(matching_presents)
    if count > 1:
        while True:
            select_present = input("Enter number of present: ").strip()
            if select_present.isdigit():
                selection = int(select_present)
                if 1 <= selection <= count:
                    break
            print("Input the number of a valid selection!")
    else:
        selection = 1
    chosen = matching_presents[selection - 1]
    return (chosen[0], chosen[2])  # (child_name, requested_present)
#   Test by inputting data with storeRequests(), searchForChild should show all that information formatted correctly
#   and return the correct tuple when useCase is 1
#print(searchForChild('santas/presents.txt', useCase=1))

def updateStatus(path: str, preGiven: str = None):
    """Updates the status of a selected child's present in the file."""
    selected = searchForChild(path, 1, preGiven)
    if selected == 0:
        printSlow("Error 0!\n")
        print("Called file has no contents")
        return
    if selected == 1 or not selected:
        printSlow("Error 1!\n")
        print("Entered name yields no results")
        return
    target_name, target_present = selected
    print("\nSelect new status or 0 to go back:")
    printSlow("1. Manufactured\n")
    printSlow("2. Ready For Delivery\n")
    while True:
        choice = input("Status: ").strip()
        if choice.isdigit():
            selection = int(choice)
            if selection == 0:
                printSlow("Going back...\n")
                updateStatus(path, preGiven=target_name)
                return
            if 1 <= selection <= 2:
                printSlow("Saving changes...\n")
                break
        print("Input the number of a valid selection!")
    status_new = "manufactured" if selection == 1 else "ready for delivery"
    with open(path, encoding="utf-8") as g:
        current_contents = [line.strip() for line in g.read().splitlines() if line.strip()]
    updated_one = False
    with open(path, "w", encoding="utf-8") as f:
        for line in current_contents:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) < 5:
                f.write(f"{line}\n")
                continue
            name, age, requested_p, country, status = parts[:5]
            if (
                not updated_one
                and name.lower() == target_name.lower()
                and requested_p == target_present
            ):
                f.write(f"{name}, {age}, {requested_p}, {country}, {status_new}\n")
                updated_one = True
            else:
                f.write(f"{name}, {age}, {requested_p}, {country}, {status}\n")
#   Test by inputting data with storeRequests(), searchForChild() to select a child, and updateStatus() to change the status of that child's present
#mainMenu()

def mainMenu():
    '''Calls functions based on user input'''
    #Iterate with while True, show all menu options and call them with numbers? and use match case to check and call functions
    #save contents at path santas/presents.txt
    pathMain = 'santas/presents.txt'
    ensure_storage(pathMain)
    print('Welcome to Santa\'s workshop!\nType 0 to list all supported commands')
    while True:
        userInput = input('\nEnter command number: ')
        match userInput:
            case '0':
                printSlow('0: lists all supported commands\n')
                printSlow('1: Add a present request\n')
                printSlow('2: View all present requests\n')
                printSlow('3: Search for a child\'s requested presents\n')
                printSlow('4: Update a present\'s status\n')
                printSlow('5: Clear all present requests\n')
                printSlow('6: Exit\n')
            case '1':
                storeRequests(pathMain)
            case '2':
                a = displayRequests(pathMain)
                if a == 0:
                    printSlow('Error 0!\n')
                    print('Called file has no contents')
            case '3':
                a = searchForChild(pathMain)
                if a == 0:
                    printSlow('Error 0!\n')
                    print('Called file has no contents')
                if a == 1:
                    printSlow('Error 1!\n')
                    print('Entered name yields no results')
            case '4':
                updateStatus(pathMain)
            case '5':
                clearFile(pathMain)
            case '6':
                printSlow('Exitting...\n')
                break
            case _:
                print('Please enter a valid, supported command!')
                printSlow('Type 0 to list all supported commands\n')
#   Test by calling mainMenu(), should allow user to navigate through all functions and call them with the correct input
#mainMenu()

mainMenu()