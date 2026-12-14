from sys import stdout
from time import sleep
from os import stat

def printSlow(str: str):
    '''Prints character by character, input must be a string'''
    for char in str:
        sleep(.04)
        stdout.write(char)
        stdout.flush()
#   Test by a simple sentence, should be printed character by character
#printSlow('Lorem ipsum dolor sit amet consectetur adipisicing elit.')

def storeRequests(path: str):    
    '''this is how elf is being allowed to do enter the childs details.'''
    #recieving the childs details and inputting them into the program 
    name = input("Enter the childs name: ")
    while True:
        age = input("Enter the childs age: ")
        if age.isdigit():                  #checking if the users inputs are integers
            age = int(age)
            break
        else:
            print('Please enter age as a number!')
    requested_p = input("Enter the child's requested present: ")
    country = input("Enter the childs nationality: ")
    with open(path, 'a') as f:
        f.write(f'{name.lower()}, {age}, {requested_p.lower()}, {country.lower()}, requested\n') #writing each request from the elf into a file
        printSlow("Request has been successfully saved.")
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
    printSlow('       CHRISTMAS PRESENTS      ')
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
        printSlow('-'*12)
        print('\n')
#   Test by inputting data with storeRequests(), displayRequests should show all that information formatted correctly
#storeRequests('santas/presents.txt')
#displayRequests('santas/presents.txt')

def searchForChild(path:str, useCase: int=0):
    '''searches for presents by child name given'''
    if stat(path).st_size == 0:
        return 0
    SearchForName = input("Enter the name of the child: ").lower()
    with open(path) as f:
        presents = f.read().splitlines()
    if SearchForName not in [present.split(',')[0] for present in presents]:
        return 1
    count = 0
    for present in presents:
        present = present.split(',')
        if present[0] == SearchForName:
            count += 1
            printSlow(f'{count}. {present[2]} - {present[4]}\n')
    if useCase == 0:
        return
    if count > 1:
        while True:
            selectPresent = input('Enter number of present: ')
            if selectPresent.isdigit():
                selection = int(selectPresent)
                if 0 < selection <= count:
                    break
                print('Input the number of a valid selection!')
    else:
        selection = 1
    count2 = 0
    for present in presents:
        count2 += 1
        if selection == count2:
            return present[2]

def updateStatus(path: str):
    '''updates the status of a present in the file'''
    selectedPresent = searchForChild(path, 1)
    if selectedPresent == 0:
        printSlow('Error 0!\n')
        print('Called file has no contents')
        return
    if selectedPresent == 1:
        printSlow('Error 1!\n')
        print('Entered name yields no results')
        return
    print('\nSelect new status:')
    printSlow('1. Manufactured\n')
    printSlow('2. Ready For Delivery\n')
    while True:
        updateStatus = input('Status: ')
        if updateStatus.isdigit():
            selection = int(updateStatus)
            if 1 <= selection <= 2:
                break
            print('Input the number of a valid selection!')
    match selection:
        case 1: 
            statusNew = 'manufactured'
        case 2: 
            statusNew = 'ready for delivery'
    with open(path) as g:
        currentContents = g.read().splitlines()
    with open(path, 'w') as f:
        for line in currentContents:
            line = line.split(',')
            name, age, requested_p, country, status = line
            if requested_p == selectedPresent:
                f.write(f'{name}, {age}, {requested_p}, {country},{statusNew}\n')
            else:
                f.write(f'{name}, {age}, {requested_p}, {country}, {status}\n')

def mainMenu():
    '''Calls functions based on user input'''
    #Iterate with while True, show all menu options and call them with numbers? and use match case to check and call functions
    #save contents at path santas/presents.txt
    pathMain = 'santas/presents.txt'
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
                printSlow('5: Exit\n')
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
                break
            case _:
                print('Please enter a valid, supported command!')
                printSlow('Type 0 to list all supported commands\n')
                

mainMenu()