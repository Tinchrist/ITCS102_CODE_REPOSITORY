import getpass   # used in Activities 12 and 20 to hide the password

USE_COLORS = True

if USE_COLORS == True:
    RED = "\033[38;2;220;76;76m"
    PINK = "\033[38;2;255;105;180m"
    PURPLE = "\033[38;2;165;115;235m"
    GREEN = "\033[38;2;80;200;120m"
    RESET = "\033[0m"
else:
    RED = ""
    PINK = ""
    PURPLE = ""
    GREEN = ""
    RESET = ""



#  HELPER FUNCTIONS 
def pause():
    input(PURPLE + "\nPress Enter to continue..." + RESET)


def is_whole_number(text):
    digits = "0123456789"
    if len(text) == 0:
        return False
    i = 0
    while i < len(text):
        if text[i] not in digits:
            return False
        i += 1
    return True


def is_number(text):
    digits = "0123456789"
    dots = 0
    i = 0
    while i < len(text):
        if text[i] == ".":
            dots += 1
        elif text[i] not in digits:
            return False
        i += 1
    if dots > 1 or len(text) == dots:
        return False
    return True


def get_whole_number(p):
    text = input(PURPLE + p + RESET)
    while is_whole_number(text) == False:
        print(RED + "Please enter a whole number (0, 1, 2, 3 ...)." + RESET)
        text = input(PURPLE + p + RESET)
    return int(text)


def get_number(p):
    text = input(PURPLE + p + RESET)
    while is_number(text) == False:
        print(RED + "Please enter a number (like 5 or 2.5)." + RESET)
        text = input(PURPLE + p + RESET)
    if "." in text:
        return float(text)
    return int(text)


def get_size(p, biggest):
    n = get_whole_number(p)
    while n < 1 or n > biggest:
        print(RED + "Please enter a number from 1 to", biggest, RESET)
        n = get_whole_number(p)
    return n


def yes_or_no(p):
    yes_words = ["yes", "Yes", "YES", "y", "Y"]
    no_words = ["no", "No", "NO", "n", "N"]
    answer = input(PURPLE + p + RESET)
    while answer not in yes_words and answer not in no_words:
        print(RED + "Please type yes or no." + RESET)
        answer = input(PURPLE + p + RESET)
    if answer in yes_words:
        return True
    else:
        return False


# functions from Activity 25 (also used in Activity 26)
def taga_triangle(num):
    x = num
    while x > 0:
        y = 1
        while y <= x:
            print("*", end=" ")
            y += 1
        print()
        x -= 1


def my_sum(x, y):
    return x + y


def box(size):
    x = 0
    while x <= size:
        y = 0
        while y <= size:
            if y == 0 or x == 0 or x == size or y == size:
                print("*", end=" ")
            else:
                print(" ", end=" ")
            y += 1
        print()
        x += 1


def my_factorial(number):
    fact = 1
    x = number
    while x > 0:
        fact *= x
        x -= 1
    return fact


#  TOPIC DEFINITIONS AND EXAMPLES 
def about_print():
    print(PINK + "\n================== " + "PRINT DEFINITION" + " ==================" + RESET)
    print(GREEN + "- " + RESET + "print() is a built-in function that shows text, numbers, or other values on the screen.")
    print(GREEN + "- " + RESET + "Text (a string) must be inside quotes. Numbers do not need quotes.")
    print(GREEN + "- " + RESET + "REMEMBER: 1) type print in small letters  2) use parentheses ( ) and not brackets")
    print(GREEN + "- " + RESET + "          3) use the same kind of quotes at the start and the end: ' ' or \" \"")
    print(GREEN + "- " + RESET + "Escape sequences (like \\n and \\t) have their own topic: see ESCAPE SEQUENCES in the main menu.")
    print(GREEN + "- " + RESET + "end=\" \" keeps the next print() on the same line.")
    print(PINK + "==================================================" + RESET)


def examples_print():
    print(PINK + "\n================== " + "EXAMPLES OF PRINT" + " ==================" + RESET)
    print(PINK + "\n------ " + "Activity 2: Hello World" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "print(\"Hello World and Hello Philippiness and Hello Everyone\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Hello World and Hello Philippiness and Hello Everyone" + RESET)
    print(PINK + "\n------ " + "Activity 6 (online class): input() and print()" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "name = input(\"What is your name ? --> \")   # in the program, you type this")
    print(PURPLE + "|" + RESET + "   " + "print(\"Hi, \", name, \", how are you doing today?\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "What is your name ? --> Ana" + RESET)
    print(GREEN + "|   " + "Hi,  Ana , how are you doing today?" + RESET)
    print(PINK + "\n------ " + "Activity 3: printing several values with commas" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "firstname = \"Christin\"")
    print(PURPLE + "|" + RESET + "   " + "surname = \"Merle\"")
    print(PURPLE + "|" + RESET + "   " + "print(\"Hi my name is\", firstname, surname)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Hi my name is Christin Merle" + RESET)
    print(PINK + "==================================================" + RESET)


def about_escape():
    print(PINK + "\n================== " + "ESCAPE SEQUENCES DEFINITION" + " ==================" + RESET)
    print(GREEN + "- " + RESET + "An escape sequence starts with a backslash ( \\ ) inside a string.")
    print(GREEN + "- " + RESET + "It stands for a character that is hard to type, or it changes how the text looks.")
    print(GREEN + "- " + RESET + "  \\n   = new line")
    print(GREEN + "- " + RESET + "  \\t   = tab (a wide space)")
    print(GREEN + "- " + RESET + "  \\\\   = prints one backslash")
    print(GREEN + "- " + RESET + "  \\'   = prints a single quote     \\\"   = prints a double quote")
    print(GREEN + "- " + RESET + "  \\r   = carriage return           \\b   = backspace")
    print(GREEN + "- " + RESET + "REMEMBER: a backslash \\ is different from a slash /")
    print(PINK + "==================================================" + RESET)


def examples_escape():
    print(PINK + "\n================== " + "EXAMPLES OF ESCAPE SEQUENCES" + " ==================" + RESET)
    print(PINK + "\n------ " + "Activity 4: Escape sequence \\n (new line)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "motto = \"It is what it  is.\\nLet fate guide my way through life\"")
    print(PURPLE + "|" + RESET + "   " + "print(motto)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "It is what it  is." + RESET)
    print(GREEN + "|   " + "Let fate guide my way through life" + RESET)
    print(PINK + "\n------ " + "Activity 4: Escape sequences \\t and \\n" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "print(\"Name:\\tChristin\\nCourse:\\tBSIT\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Name:\tChristin" + RESET)
    print(GREEN + "|   " + "Course:\tBSIT" + RESET)
    print(PINK + "\n------ " + "Code Challenge 1: Star banner (shortened idea)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "top = \"\\t\\t*\"")
    print(PURPLE + "|" + RESET + "   " + "middle = \"\\t*\\t\\t*\"")
    print(PURPLE + "|" + RESET + "   " + "print(top + \"\\n\" + middle + \"\\n\" + top)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "\t\t*" + RESET)
    print(GREEN + "|   " + "\t*\t\t*" + RESET)
    print(GREEN + "|   " + "\t\t*" + RESET)
    print(PINK + "\n------ " + "Escape sequence \\\\ (backslash)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "print(\"C:\\\\Users\\\\Christin\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "C:\\Users\\Christin" + RESET)
    print(PINK + "\n------ " + "Escape sequence \\r (carriage return)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "print(\"Let fate\\rguide\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "guideate   <- \"guide\" went back to the start and overwrote \"Let f\"" + RESET)
    print(PINK + "\n------ " + "Escape sequence \\b (backspace)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "print(\"Let fate\\b guide\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Let fat guide   <- \\b moved back and the space replaced the \"e\"" + RESET)
    print(PINK + "\n------ " + "Extra: quotes inside a string" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "print(\"She said \\\"hello\\\"\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "She said \"hello\"" + RESET)
    print(PINK + "==================================================" + RESET)


def about_variables():
    print(PINK + "\n================== " + "VARIABLES & DATA TYPES DEFINITION" + " ==================" + RESET)
    print(GREEN + "- " + RESET + "A variable is a name that stores a value so you can use it again later.")
    print(GREEN + "- " + RESET + "A data type tells Python what kind of value it is. There are four basic types:")
    print(GREEN + "- " + RESET + "  str   = text inside quotes, like \"Christin\"")
    print(GREEN + "- " + RESET + "  int   = whole numbers, like 18 or -5")
    print(GREEN + "- " + RESET + "  float = numbers with a decimal point, like 1.47")
    print(GREEN + "- " + RESET + "  bool  = True or False (capital first letter, no quotes)")
    print(GREEN + "- " + RESET + "type() shows the data type of a value.")
    print(GREEN + "- " + RESET + "input() always gives text, so use int() or float() to change it to a number.")
    print(GREEN + "- " + RESET + "eval() changes typed text into a real value, like the number 5 or 2.5.")
    print(PINK + "==================================================" + RESET)


def examples_variables():
    print(PINK + "\n================== " + "EXAMPLES OF VARIABLES & DATA TYPES" + " ==================" + RESET)
    print(PINK + "\n------ " + "Activity 3: Variables" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "myAge = 18")
    print(PURPLE + "|" + RESET + "   " + "myHeight = 1.47")
    print(PURPLE + "|" + RESET + "   " + "firstname = \"Christin\"")
    print(PURPLE + "|" + RESET + "   " + "isAlive = True")
    print(PURPLE + "|" + RESET + "   " + "print(\"Hi my name is\", firstname)")
    print(PURPLE + "|" + RESET + "   " + "print(\"and I am\", myAge)")
    print(PURPLE + "|" + RESET + "   " + "print(\"My current height right now is(in meters):\", myHeight)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Hi my name is Christin" + RESET)
    print(GREEN + "|   " + "and I am 18" + RESET)
    print(GREEN + "|   " + "My current height right now is(in meters): 1.47" + RESET)
    print(PINK + "\n------ " + "Activity 3: Data types with type()" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "myAge = 18")
    print(PURPLE + "|" + RESET + "   " + "myHeight = 1.47")
    print(PURPLE + "|" + RESET + "   " + "firstname = \"Christin\"")
    print(PURPLE + "|" + RESET + "   " + "isAlive = True")
    print(PURPLE + "|" + RESET + "   " + "print(type(myAge))")
    print(PURPLE + "|" + RESET + "   " + "print(type(myHeight))")
    print(PURPLE + "|" + RESET + "   " + "print(type(firstname))")
    print(PURPLE + "|" + RESET + "   " + "print(type(isAlive))")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "<class 'int'>" + RESET)
    print(GREEN + "|   " + "<class 'float'>" + RESET)
    print(GREEN + "|   " + "<class 'str'>" + RESET)
    print(GREEN + "|   " + "<class 'bool'>" + RESET)
    print(PINK + "\n------ " + "Activity 6: eval() and type()" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "x = eval(\"2.5\")   # in the program, you type this")
    print(PURPLE + "|" + RESET + "   " + "print(type(x))")
    print(PURPLE + "|" + RESET + "   " + "print(\"x + 8 =\", x + 8)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "<class 'float'>" + RESET)
    print(GREEN + "|   " + "x + 8 = 10.5" + RESET)
    print(PINK + "==================================================" + RESET)


def about_operators():
    print(PINK + "\n================== " + "OPERATORS DEFINITION" + " ==================" + RESET)
    print(GREEN + "- " + RESET + "Operators do something with values.")
    print(GREEN + "- " + RESET + "Arithmetic : +  -  *  /  //  **  %   (// floor division, ** exponent, % remainder)")
    print(GREEN + "- " + RESET + "Assignment : =  +=  -=  *=  /=       (total += 5 means total = total + 5)")
    print(GREEN + "- " + RESET + "Relational : >  <  >=  <=  ==  !=    (the answer is True or False)")
    print(GREEN + "- " + RESET + "Logical    : and  or  not            (combine True/False values)")
    print(GREEN + "- " + RESET + "REMEMBER: = stores a value, == compares two values.")
    print(PINK + "==================================================" + RESET)


def examples_operators():
    print(PINK + "\n================== " + "EXAMPLES OF OPERATORS" + " ==================" + RESET)
    print(PINK + "\n------ " + "Activity 5: Arithmetic operators" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "a = 125")
    print(PURPLE + "|" + RESET + "   " + "b = 4")
    print(PURPLE + "|" + RESET + "   " + "print(\"The sum of \", a, \"plus\", b, \"is\", a + b)")
    print(PURPLE + "|" + RESET + "   " + "print(\"The quotient of \", a, \"and\", b, \"is\", a / b)")
    print(PURPLE + "|" + RESET + "   " + "print(\"The floordivision of \", a, \"and\", b, \"is\", a // b)")
    print(PURPLE + "|" + RESET + "   " + "print(\"The modulus of \", a, \"and\", b, \"is\", a % b)")
    print(PURPLE + "|" + RESET + "   " + "print(\"The exponentation of \", a, \"and\", b, \"is\", a ** b)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "The sum of  125 plus 4 is 129" + RESET)
    print(GREEN + "|   " + "The quotient of  125 and 4 is 31.25" + RESET)
    print(GREEN + "|   " + "The floordivision of  125 and 4 is 31" + RESET)
    print(GREEN + "|   " + "The modulus of  125 and 4 is 1" + RESET)
    print(GREEN + "|   " + "The exponentation of  125 and 4 is 244140625" + RESET)
    print(PINK + "\n------ " + "Activity 9: Relational operators" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "x = 4")
    print(PURPLE + "|" + RESET + "   " + "y = 4")
    print(PURPLE + "|" + RESET + "   " + "print(x > y)")
    print(PURPLE + "|" + RESET + "   " + "print(x >= y)")
    print(PURPLE + "|" + RESET + "   " + "print(x == y)")
    print(PURPLE + "|" + RESET + "   " + "print(\"sample\" != \"Sample\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "False" + RESET)
    print(GREEN + "|   " + "True" + RESET)
    print(GREEN + "|   " + "True" + RESET)
    print(GREEN + "|   " + "True" + RESET)
    print(PINK + "\n------ " + "Activity 7: Assignment operators (shortened)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "total = 0")
    print(PURPLE + "|" + RESET + "   " + "n1 = 5       # in the program, you type the numbers")
    print(PURPLE + "|" + RESET + "   " + "total = total + n1")
    print(PURPLE + "|" + RESET + "   " + "n2 = 10")
    print(PURPLE + "|" + RESET + "   " + "total = total + n2")
    print(PURPLE + "|" + RESET + "   " + "n8 = 3")
    print(PURPLE + "|" + RESET + "   " + "total = total * n8")
    print(PURPLE + "|" + RESET + "   " + "n9 = 4")
    print(PURPLE + "|" + RESET + "   " + "total = total - n9")
    print(PURPLE + "|" + RESET + "   " + "print(\"The sum is\", total)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "The sum is 41" + RESET)
    print(PINK + "\n------ " + "Activity 8: += with strings" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "hobbies = \"\"   # blank string")
    print(PURPLE + "|" + RESET + "   " + "h = \"reading\"   # in the program, you type this")
    print(PURPLE + "|" + RESET + "   " + "hobbies += h + \",\"")
    print(PURPLE + "|" + RESET + "   " + "h = \"sleeping\"")
    print(PURPLE + "|" + RESET + "   " + "hobbies += h + \",\"")
    print(PURPLE + "|" + RESET + "   " + "print(\"So, my hobbies are\", hobbies)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "So, my hobbies are reading,sleeping," + RESET)
    print(PINK + "\n------ " + "Activity 10: Logical operators" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "a = 10")
    print(PURPLE + "|" + RESET + "   " + "b = 4")
    print(PURPLE + "|" + RESET + "   " + "c = 8")
    print(PURPLE + "|" + RESET + "   " + "print(a > b or c < a)")
    print(PURPLE + "|" + RESET + "   " + "print(a > b or c < a and c == b)")
    print(PURPLE + "|" + RESET + "   " + "print(not (a > b or c < a and c == b))")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "True" + RESET)
    print(GREEN + "|   " + "True" + RESET)
    print(GREEN + "|   " + "False" + RESET)
    print(PINK + "\n------ " + "Code Challenge 2: Peso breakdown (shortened)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "money = 3786")
    print(PURPLE + "|" + RESET + "   " + "Tsand = money // 1000")
    print(PURPLE + "|" + RESET + "   " + "money = money - Tsand * 1000")
    print(PURPLE + "|" + RESET + "   " + "Fhundreds = money // 500")
    print(PURPLE + "|" + RESET + "   " + "money = money - Fhundreds * 500")
    print(PURPLE + "|" + RESET + "   " + "print(\"you hold a thousand bills worth\", Tsand, \"each\")")
    print(PURPLE + "|" + RESET + "   " + "print(\"you hold a fivehundreads bills worth\", Fhundreds, \"each\")")
    print(PURPLE + "|" + RESET + "   " + "print(\"money left:\", money)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "you hold a thousand bills worth 3 each" + RESET)
    print(GREEN + "|   " + "you hold a fivehundreads bills worth 1 each" + RESET)
    print(GREEN + "|   " + "money left: 286" + RESET)
    print(PINK + "==================================================" + RESET)


def about_conditionals():
    print(PINK + "\n================== " + "CONDITIONALS DEFINITION" + " ==================" + RESET)
    print(GREEN + "- " + RESET + "Conditionals let the program make a decision using if, elif and else.")
    print(GREEN + "- " + RESET + "if   : runs its block when the condition is True.")
    print(GREEN + "- " + RESET + "elif : checks another condition when the ones before it were False.")
    print(GREEN + "- " + RESET + "else : runs when none of the conditions were True.")
    print(GREEN + "- " + RESET + "Only the first True block runs. A condition inside another condition is nested.")
    print(GREEN + "- " + RESET + "REMEMBER: end the if / elif / else line with a colon (:) and indent the block.")
    print(PINK + "==================================================" + RESET)


def examples_conditionals():
    print(PINK + "\n================== " + "EXAMPLES OF CONDITIONALS" + " ==================" + RESET)
    print(PINK + "\n------ " + "Activity 11: Login (if / else)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "username = \"chrizzy\"")
    print(PURPLE + "|" + RESET + "   " + "password = \"stevenuniverse1\"")
    print(PURPLE + "|" + RESET + "   " + "u = \"chrizzy\"       # in the program, you type this")
    print(PURPLE + "|" + RESET + "   " + "p = \"wrong\"         # and this")
    print(PURPLE + "|" + RESET + "   " + "if username == u and p == password:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"ACCESS GRANTED\")")
    print(PURPLE + "|" + RESET + "   " + "else:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"ACCESS DENIED\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "ACCESS DENIED" + RESET)
    print(PINK + "\n------ " + "Activity 12: Login with getpass" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "import getpass")
    print(PURPLE + "|" + RESET + "   " + "username = 'chrizzy'")
    print(PURPLE + "|" + RESET + "   " + "password = 'stevenuniverse1'")
    print(PURPLE + "|" + RESET + "   " + "u = input('Input Username ----> ')")
    print(PURPLE + "|" + RESET + "   " + "p = getpass.getpass('Input Password ----> ')   # the typed password is hidden")
    print(PURPLE + "|" + RESET + "   " + "if username == u and p == password:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"ACCESS GRANTED\")")
    print(PURPLE + "|" + RESET + "   " + "else:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"ACCESS DENIED\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Input Username ----> chrizzy" + RESET)
    print(GREEN + "|   " + "Input Password ----> (hidden)" + RESET)
    print(GREEN + "|   " + "ACCESS GRANTED" + RESET)
    print(PINK + "\n------ " + "Activity 13: Age brackets (shortened)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "age = 15")
    print(PURPLE + "|" + RESET + "   " + "if age >= 1 and age <= 5:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"INFANT\")")
    print(PURPLE + "|" + RESET + "   " + "elif age >= 6 and age <= 12:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"KID\")")
    print(PURPLE + "|" + RESET + "   " + "elif age >= 13 and age <= 19:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"TEENAGER\")")
    print(PURPLE + "|" + RESET + "   " + "else:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"ADULT OR OLDER\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "TEENAGER" + RESET)
    print(PINK + "\n------ " + "Activity 14: Loan interest (nested if)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "age = 25")
    print(PURPLE + "|" + RESET + "   " + "is_employed = True")
    print(PURPLE + "|" + RESET + "   " + "credit_score = 800")
    print(PURPLE + "|" + RESET + "   " + "annual_income = 50000")
    print(PURPLE + "|" + RESET + "   " + "has_collateral = True")
    print(PURPLE + "|" + RESET + "   " + "if age >= 21 and is_employed:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"Applicant pass baseline requirement\")")
    print(PURPLE + "|" + RESET + "   " + "    if credit_score >= 750:")
    print(PURPLE + "|" + RESET + "   " + "        if annual_income >= 10000 and has_collateral:")
    print(PURPLE + "|" + RESET + "   " + "            base_interest_rate = 4.5")
    print(PURPLE + "|" + RESET + "   " + "        else:")
    print(PURPLE + "|" + RESET + "   " + "            base_interest_rate = 5.0")
    print(PURPLE + "|" + RESET + "   " + "        print(\"Your interest rate is\", base_interest_rate)")
    print(PURPLE + "|" + RESET + "   " + "else:")
    print(PURPLE + "|" + RESET + "   " + "    print(\"Applicant does not meet the baseline requirements\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Applicant pass baseline requirement" + RESET)
    print(GREEN + "|   " + "Your interest rate is 4.5" + RESET)
    print(PINK + "\n------ " + "Code Challenge 3: Shipping fee (shortened)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "Weight = 3")
    print(PURPLE + "|" + RESET + "   " + "Distance = 200")
    print(PURPLE + "|" + RESET + "   " + "is_Express = False")
    print(PURPLE + "|" + RESET + "   " + "is_International = False")
    print(PURPLE + "|" + RESET + "   " + "base_cost = (Weight * 2.5) + (Distance * 0.15)")
    print(PURPLE + "|" + RESET + "   " + "if Distance <= 100 and Weight <= 2 and not is_Express and not is_International:")
    print(PURPLE + "|" + RESET + "   " + "    Total = 0")
    print(PURPLE + "|" + RESET + "   " + "elif is_International and is_Express:")
    print(PURPLE + "|" + RESET + "   " + "    Total = (base_cost * 1.4) + 50")
    print(PURPLE + "|" + RESET + "   " + "else:")
    print(PURPLE + "|" + RESET + "   " + "    Total = base_cost")
    print(PURPLE + "|" + RESET + "   " + "print(\"Total: PHP\", round(Total, 2))")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Total: PHP 37.5" + RESET)
    print(PINK + "==================================================" + RESET)


def about_loops():
    print(PINK + "\n================== " + "LOOPS DEFINITION" + " ==================" + RESET)
    print(GREEN + "- " + RESET + "A loop repeats code. A while loop repeats as long as its condition is True.")
    print(GREEN + "- " + RESET + "A for loop repeats a set number of times: for bilang in range(1, 11, 1):")
    print(GREEN + "- " + RESET + "  range(start, stop, step) starts at start and stops BEFORE stop.")
    print(GREEN + "- " + RESET + "You need something that changes inside the loop, or it never stops:")
    print(GREEN + "- " + RESET + "  - a counter, like i = 1 ... i += 1")
    print(GREEN + "- " + RESET + "  - or a flag, like running = True ... running = False")
    print(GREEN + "- " + RESET + "A loop inside another loop is called nested. It is used to make patterns.")
    print(GREEN + "- " + RESET + "REMEMBER: always change the counter or the flag inside the loop.")
    print(PINK + "==================================================" + RESET)


def examples_loops():
    print(PINK + "\n================== " + "EXAMPLES OF LOOPS" + " ==================" + RESET)
    print(PINK + "\n------ " + "Activity 15: for loop with range()" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "for bilang in range(15):")
    print(PURPLE + "|" + RESET + "   " + "    print(\"im washing dirty clothes right now\")")
    print(PURPLE + "|" + RESET + "   " + "name = input(\"HI, what is your name? \")   # in the program, you type this")
    print(PURPLE + "|" + RESET + "   " + "print(\"Nice to meet you,\", name)")
    print(PURPLE + "|" + RESET + "   " + "print(\"clothes cleaning is done now\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "im washing dirty clothes right now   (this line shows 15 times)" + RESET)
    print(GREEN + "|   " + "HI, what is your name? Ana" + RESET)
    print(GREEN + "|   " + "Nice to meet you, Ana" + RESET)
    print(GREEN + "|   " + "clothes cleaning is done now" + RESET)
    print(PINK + "\n------ " + "Activity 16: for loop with start, stop and step" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "for bilang in range(1, 11, 1):")
    print(PURPLE + "|" + RESET + "   " + "    print(bilang)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "1  2  3  4  5  6  7  8  9  10   (one number per line)" + RESET)
    print(PINK + "\n------ " + "Activity 17: for loop with end" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "for y in range(1, 16, 1):")
    print(PURPLE + "|" + RESET + "   " + "    print(y, end=\" - \")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "1 - 2 - 3 - 4 - 5 - 6 - 7 - 8 - 9 - 10 - 11 - 12 - 13 - 14 - 15 -" + RESET)
    print(PINK + "\n------ " + "Activity 18: Nested for loop" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "for a in range(10, 0, -1):")
    print(PURPLE + "|" + RESET + "   " + "    for b in range(1, 11, 1):")
    print(PURPLE + "|" + RESET + "   " + "        print(b, end=\" \")")
    print(PURPLE + "|" + RESET + "   " + "    print(\"im here\", end=\" ---> \")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "1 2 3 4 5 6 7 8 9 10 im here --->   (this repeats 10 times on the same line)" + RESET)
    print(PINK + "\n------ " + "Activity 19: Nested while (star triangle)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "x = 1")
    print(PURPLE + "|" + RESET + "   " + "while x <= 4:")
    print(PURPLE + "|" + RESET + "   " + "    y = 1")
    print(PURPLE + "|" + RESET + "   " + "    while y <= x:")
    print(PURPLE + "|" + RESET + "   " + "        print(\"*\", end=\" \")")
    print(PURPLE + "|" + RESET + "   " + "        y += 1")
    print(PURPLE + "|" + RESET + "   " + "    print(\" - yeheyyy\")")
    print(PURPLE + "|" + RESET + "   " + "    x += 1")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "*  - yeheyyy" + RESET)
    print(GREEN + "|   " + "* *  - yeheyyy" + RESET)
    print(GREEN + "|   " + "* * *  - yeheyyy" + RESET)
    print(GREEN + "|   " + "* * * *  - yeheyyy" + RESET)
    print(PINK + "\n------ " + "Activity 20: Login loop with getpass" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "from getpass import getpass")
    print(PURPLE + "|" + RESET + "   " + "u = \"tinlemer\"")
    print(PURPLE + "|" + RESET + "   " + "p = \"meow1234\"")
    print(PURPLE + "|" + RESET + "   " + "isLoggedIn = False")
    print(PURPLE + "|" + RESET + "   " + "while isLoggedIn == False:")
    print(PURPLE + "|" + RESET + "   " + "    username = input(\"Username: \")")
    print(PURPLE + "|" + RESET + "   " + "    password = getpass(\"Password: \")   # the typed password is hidden")
    print(PURPLE + "|" + RESET + "   " + "    if username == u and password == p:")
    print(PURPLE + "|" + RESET + "   " + "        print(\"Login Successful\")")
    print(PURPLE + "|" + RESET + "   " + "        isLoggedIn = True")
    print(PURPLE + "|" + RESET + "   " + "    else:")
    print(PURPLE + "|" + RESET + "   " + "        print(\"Login Failed\")")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Username: abc" + RESET)
    print(GREEN + "|   " + "Password: (hidden)" + RESET)
    print(GREEN + "|   " + "Login Failed" + RESET)
    print(GREEN + "|   " + "Username: tinlemer" + RESET)
    print(GREEN + "|   " + "Password: (hidden)" + RESET)
    print(GREEN + "|   " + "Login Successful" + RESET)
    print(PINK + "\n------ " + "Activity 21: while loop with a flag (shortened)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "total = 0")
    print(PURPLE + "|" + RESET + "   " + "numbers = [5, 3, 0]   # in the program, you type these")
    print(PURPLE + "|" + RESET + "   " + "i = 0")
    print(PURPLE + "|" + RESET + "   " + "tuloy = True")
    print(PURPLE + "|" + RESET + "   " + "while tuloy == True:")
    print(PURPLE + "|" + RESET + "   " + "    x = numbers[i]")
    print(PURPLE + "|" + RESET + "   " + "    i += 1")
    print(PURPLE + "|" + RESET + "   " + "    if x == 0:")
    print(PURPLE + "|" + RESET + "   " + "        print(\"Loop is terminated.\")")
    print(PURPLE + "|" + RESET + "   " + "        tuloy = False")
    print(PURPLE + "|" + RESET + "   " + "    else:")
    print(PURPLE + "|" + RESET + "   " + "        total += x")
    print(PURPLE + "|" + RESET + "   " + "        print(\"Current total is: \", total)")
    print(PURPLE + "|" + RESET + "   " + "print(\"Total of all number is, \", total)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Current total is:  5" + RESET)
    print(GREEN + "|   " + "Current total is:  8" + RESET)
    print(GREEN + "|   " + "Loop is terminated." + RESET)
    print(GREEN + "|   " + "Total of all number is,  8" + RESET)
    print(PINK + "\n------ " + "Code Challenge 4: Star triangle and number triangle" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "for x in range(10, 0, -1):")
    print(PURPLE + "|" + RESET + "   " + "    for y in range(0, x):")
    print(PURPLE + "|" + RESET + "   " + "        print('*', end=' ')")
    print(PURPLE + "|" + RESET + "   " + "    print(' ')")
    print(PURPLE + "|" + RESET + "   " + "for c in range(1, 6, 1):")
    print(PURPLE + "|" + RESET + "   " + "    for d in range(1, c):")
    print(PURPLE + "|" + RESET + "   " + "        print(c, end=' ')")
    print(PURPLE + "|" + RESET + "   " + "    print(c)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "* * * * * * * * * *" + RESET)
    print(GREEN + "|   " + "* * * * * * * * *" + RESET)
    print(GREEN + "|   " + "* * * * * * * *" + RESET)
    print(GREEN + "|   " + "* * * * * * *" + RESET)
    print(GREEN + "|   " + "* * * * * *" + RESET)
    print(GREEN + "|   " + "* * * * *" + RESET)
    print(GREEN + "|   " + "* * * *" + RESET)
    print(GREEN + "|   " + "* * *" + RESET)
    print(GREEN + "|   " + "* *" + RESET)
    print(GREEN + "|   " + "*" + RESET)
    print(GREEN + "|   " + "1" + RESET)
    print(GREEN + "|   " + "2 2" + RESET)
    print(GREEN + "|   " + "3 3 3" + RESET)
    print(GREEN + "|   " + "4 4 4 4" + RESET)
    print(GREEN + "|   " + "5 5 5 5 5" + RESET)
    print(PINK + "\n------ " + "Code Challenge 5: X pattern (size 5)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "size = int(input(\"input size of x:\"))   # in the program, you type this")
    print(PURPLE + "|" + RESET + "   " + "for x in range(size):")
    print(PURPLE + "|" + RESET + "   " + "    for y in range(size):")
    print(PURPLE + "|" + RESET + "   " + "        if x == y or x + y == size-1:")
    print(PURPLE + "|" + RESET + "   " + "            print(\"*\", end=\" \")")
    print(PURPLE + "|" + RESET + "   " + "        else:")
    print(PURPLE + "|" + RESET + "   " + "            print(\" \", end=\" \")")
    print(PURPLE + "|" + RESET + "   " + "    print()")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "*       *" + RESET)
    print(GREEN + "|   " + "  *   *" + RESET)
    print(GREEN + "|   " + "    *" + RESET)
    print(GREEN + "|   " + "  *   *" + RESET)
    print(GREEN + "|   " + "*       *" + RESET)
    print(PINK + "\n------ " + "Code Challenge 6: Floyd's triangle" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "num = 1")
    print(PURPLE + "|" + RESET + "   " + "row = 0")
    print(PURPLE + "|" + RESET + "   " + "while row < 4:")
    print(PURPLE + "|" + RESET + "   " + "    col = 0")
    print(PURPLE + "|" + RESET + "   " + "    while col <= row:")
    print(PURPLE + "|" + RESET + "   " + "        print(num, end=\" \")")
    print(PURPLE + "|" + RESET + "   " + "        num += 1")
    print(PURPLE + "|" + RESET + "   " + "        col += 1")
    print(PURPLE + "|" + RESET + "   " + "    print()")
    print(PURPLE + "|" + RESET + "   " + "    row += 1")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "1 " + RESET)
    print(GREEN + "|   " + "2 3 " + RESET)
    print(GREEN + "|   " + "4 5 6 " + RESET)
    print(GREEN + "|   " + "7 8 9 10 " + RESET)
    print(PINK + "\n------ " + "Code Challenge 7: Diamond" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "s = 3")
    print(PURPLE + "|" + RESET + "   " + "i = 1")
    print(PURPLE + "|" + RESET + "   " + "while i <= s:")
    print(PURPLE + "|" + RESET + "   " + "    print(\" \" * (s - i) + \"* \" * i)")
    print(PURPLE + "|" + RESET + "   " + "    i += 1")
    print(PURPLE + "|" + RESET + "   " + "i = s - 1")
    print(PURPLE + "|" + RESET + "   " + "while i > 0:")
    print(PURPLE + "|" + RESET + "   " + "    print(\" \" * (s - i) + \"* \" * i)")
    print(PURPLE + "|" + RESET + "   " + "    i -= 1")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "  * " + RESET)
    print(GREEN + "|   " + " * * " + RESET)
    print(GREEN + "|   " + "* * * " + RESET)
    print(GREEN + "|   " + " * * " + RESET)
    print(GREEN + "|   " + "  * " + RESET)
    print(PINK + "==================================================" + RESET)


def about_lists():
    print(PINK + "\n================== " + "LISTS DEFINITION" + " ==================" + RESET)
    print(GREEN + "- " + RESET + "A list keeps many items in one variable, in order, inside square brackets [ ].")
    print(GREEN + "- " + RESET + "Index numbers start at 0. The last item is -1. list[0:3] (slicing) gets part of the list.")
    print(GREEN + "- " + RESET + "append(x) adds to the end.      insert(i, x) adds at position i.")
    print(GREEN + "- " + RESET + "pop() removes the last item.    pop(i) removes the item at position i.")
    print(GREEN + "- " + RESET + "remove(x) removes the item with that value.   len(list) counts the items.")
    print(GREEN + "- " + RESET + "reverse() flips the order.      x in list checks if x is inside the list.")
    print(PINK + "==================================================" + RESET)


def examples_lists():
    print(PINK + "\n================== " + "EXAMPLES OF LISTS" + " ==================" + RESET)
    print(PINK + "\n------ " + "Activity 22: Adding and removing items" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "fruit_basket = [\"lipute\", \"longgan\", \"atis\", \"sampalok\"]")
    print(PURPLE + "|" + RESET + "   " + "fruit_basket.append(\"katmon\")")
    print(PURPLE + "|" + RESET + "   " + "print(fruit_basket)")
    print(PURPLE + "|" + RESET + "   " + "fruit_basket.insert(1, \"pili\")")
    print(PURPLE + "|" + RESET + "   " + "print(fruit_basket)")
    print(PURPLE + "|" + RESET + "   " + "fruit_basket.pop(0)")
    print(PURPLE + "|" + RESET + "   " + "fruit_basket.remove(\"sampalok\")")
    print(PURPLE + "|" + RESET + "   " + "print(fruit_basket)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "['lipute', 'longgan', 'atis', 'sampalok', 'katmon']" + RESET)
    print(GREEN + "|   " + "['lipute', 'pili', 'longgan', 'atis', 'sampalok', 'katmon']" + RESET)
    print(GREEN + "|   " + "['pili', 'longgan', 'atis', 'katmon']" + RESET)
    print(PINK + "\n------ " + "Activity 22: Index and slicing" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "fruit_basket = [\"lipute\", \"longgan\", \"atis\", \"sampalok\", \"mansanas\"]")
    print(PURPLE + "|" + RESET + "   " + "print(fruit_basket[0])")
    print(PURPLE + "|" + RESET + "   " + "print(fruit_basket[-1])")
    print(PURPLE + "|" + RESET + "   " + "print(fruit_basket[0:3])")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "lipute" + RESET)
    print(GREEN + "|   " + "mansanas" + RESET)
    print(GREEN + "|   " + "['lipute', 'longgan', 'atis']" + RESET)
    print(PINK + "\n------ " + "Activity 23: Anime lists (shortened to one genre)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "shonen = []")
    print(PURPLE + "|" + RESET + "   " + "shonen.append(\"Naruto\")   # in the program, you type the title")
    print(PURPLE + "|" + RESET + "   " + "print('List of Shonen:')")
    print(PURPLE + "|" + RESET + "   " + "print(shonen)")
    print(PURPLE + "|" + RESET + "   " + "rem = 'yes'   # in the program, you type yes or no")
    print(PURPLE + "|" + RESET + "   " + "if rem == 'yes':")
    print(PURPLE + "|" + RESET + "   " + "    shonen.remove('Naruto')   # you type the title to remove")
    print(PURPLE + "|" + RESET + "   " + "    print(shonen)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "List of Shonen:" + RESET)
    print(GREEN + "|   " + "['Naruto']" + RESET)
    print(GREEN + "|   " + "[]" + RESET)
    print(PINK + "\n------ " + "Activity 24: Jeepney passengers" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "passengers = []")
    print(PURPLE + "|" + RESET + "   " + "passengers.append(\"Ana\")")
    print(PURPLE + "|" + RESET + "   " + "passengers.append(\"Ben\")")
    print(PURPLE + "|" + RESET + "   " + "passengers.insert(0, \"Cara\")")
    print(PURPLE + "|" + RESET + "   " + "print(\"Sakay:\", passengers)")
    print(PURPLE + "|" + RESET + "   " + "print(passengers.pop(0), \"got off at the front\")")
    print(PURPLE + "|" + RESET + "   " + "print(passengers.pop(), \"got off at the door\")")
    print(PURPLE + "|" + RESET + "   " + "print(\"Sakay:\", passengers)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "Sakay: ['Cara', 'Ana', 'Ben']" + RESET)
    print(GREEN + "|   " + "Cara got off at the front" + RESET)
    print(GREEN + "|   " + "Ben got off at the door" + RESET)
    print(GREEN + "|   " + "Sakay: ['Ana']" + RESET)
    print(PINK + "==================================================" + RESET)


def about_functions():
    print(PINK + "\n================== " + "FUNCTIONS DEFINITION" + " ==================" + RESET)
    print(GREEN + "- " + RESET + "A function is a block of code you can reuse. Make one with def.")
    print(GREEN + "- " + RESET + "Parameters are the inputs of the function, written inside the parentheses.")
    print(GREEN + "- " + RESET + "return sends a result back to the place where the function was called.")
    print(GREEN + "- " + RESET + "Call a function by writing its name with values: my_sum(30, 2)")
    print(GREEN + "- " + RESET + "REMEMBER: define the function before you call it, and indent its body.")
    print(PINK + "==================================================" + RESET)


def examples_functions():
    print(PINK + "\n================== " + "EXAMPLES OF FUNCTIONS" + " ==================" + RESET)
    print(PINK + "\n------ " + "Activity 25: Function with a loop (while version)" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "def taga_triangle(num):")
    print(PURPLE + "|" + RESET + "   " + "    x = num")
    print(PURPLE + "|" + RESET + "   " + "    while x > 0:")
    print(PURPLE + "|" + RESET + "   " + "        y = 1")
    print(PURPLE + "|" + RESET + "   " + "        while y <= x:")
    print(PURPLE + "|" + RESET + "   " + "            print(\"*\", end=\" \")")
    print(PURPLE + "|" + RESET + "   " + "            y += 1")
    print(PURPLE + "|" + RESET + "   " + "        print()")
    print(PURPLE + "|" + RESET + "   " + "        x -= 1")
    print(PURPLE + "|" + RESET + "   " + "")
    print(PURPLE + "|" + RESET + "   " + "taga_triangle(4)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "* * * * " + RESET)
    print(GREEN + "|   " + "* * * " + RESET)
    print(GREEN + "|   " + "* * " + RESET)
    print(GREEN + "|   " + "* " + RESET)
    print(PINK + "\n------ " + "Activity 25: Function with return" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "def my_sum(x, y):")
    print(PURPLE + "|" + RESET + "   " + "    return x + y")
    print(PURPLE + "|" + RESET + "   " + "")
    print(PURPLE + "|" + RESET + "   " + "print(my_sum(30, 2))")
    print(PURPLE + "|" + RESET + "   " + "print(my_sum(14, 3) * 100)")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "32" + RESET)
    print(GREEN + "|   " + "1700" + RESET)
    print(PINK + "\n------ " + "Activity 25: Factorial" + " ------" + RESET)
    print(PURPLE + "| CODE:" + RESET)
    print(PURPLE + "|" + RESET + "   " + "def my_factorial(number):")
    print(PURPLE + "|" + RESET + "   " + "    fact = 1")
    print(PURPLE + "|" + RESET + "   " + "    x = number")
    print(PURPLE + "|" + RESET + "   " + "    while x > 0:")
    print(PURPLE + "|" + RESET + "   " + "        fact *= x")
    print(PURPLE + "|" + RESET + "   " + "        x -= 1")
    print(PURPLE + "|" + RESET + "   " + "    return fact")
    print(PURPLE + "|" + RESET + "   " + "")
    print(PURPLE + "|" + RESET + "   " + "print(my_factorial(4))")
    print(GREEN + "| OUTPUT:" + RESET)
    print(GREEN + "|   " + "24" + RESET)
    print(PINK + "==================================================" + RESET)


# ======================================================================
#  SELECTED ACTIVITIES
# ======================================================================
def activity2():
    print(PINK + "--- Activity 2: Hello World ---" + RESET)
    # comments - information message, ignored by python
    print("Hello World and Hello Philippiness and Hello Everyone")
    msg = input(PURPLE + "Now type your own greeting: " + RESET)
    print(msg)


def activity3():
    print(PINK + "--- Activity 3: Variables ---" + RESET)
    # integer variable
    myAge = 18
    currentYear = 2026
    birthYear = 2008
    myCats = 5
    dayofbirth = 4

    # float variable
    myHeight = 1.47
    myWeight = 74.96

    # string variable
    firstname = "Christin"
    surname = "Merle"
    school = "PNHS"
    birthmonth = "April"

    # boolean variable
    isAlive = True
    isagirl = True
    likescats = True
    likessleeping = True

    print("Hi my name is", firstname, surname)
    print("and I am", myAge)
    print("When I'm doing this activity, it is in the year", currentYear)
    print("I graduated highschool at", school)
    print("I was born on", birthmonth, dayofbirth, birthYear)
    print("My current height right now is(in meters):", myHeight)
    print("and also my weight currently is(in pounds):", myWeight)
    print(myCats, "cats that are alive right now, the other ones died")
    print("Hi future me if you ever revisit this, I hope you are alive and well,", isAlive)
    print("We are a girl, obviously haha", isagirl)
    print("We like cats", likescats)
    print("We like to sleep", likessleeping)

    print("\nData types of some of the variables:")
    print("myAge        ->", type(myAge))
    print("myHeight     ->", type(myHeight))
    print("firstname    ->", type(firstname))
    print("isAlive      ->", type(isAlive))


def activity4():
    print(PINK + "--- Activity 4: Escape Sequences ---" + RESET)

    motto = "It is what it  is.\nLet fate guide my way through life"
    print(motto)
    print("\nEscape sequences:")
    print("\\n  = new line")
    print("\\t  = tab")
    print("\\r  = carriage return")
    print("\\\\  = backslash (different from /)")
    print("\\*  = asterisk")
    print("\\b  = backspace")
    print("\nSee it in action:")
    print("Name:\tChristin\nCourse:\tBSIT")


def activity5():
    print(PINK + "--- Activity 5: Arithmetic Operators ---" + RESET)
    a = get_whole_number("Enter the first number: ")
    b = get_whole_number("Enter the second number: ")
    print("The sum of ", a, "plus", b, "is", a + b)
    print("The difference of ", a, "minus", b, "is", a - b)
    print("The product of ", a, "times", b, "is", a * b)
    if b == 0:
        print(RED + "Division, floor division and modulus can not be done when b is 0." + RESET)
    else:
        print("The quotient of ", a, "and", b, "is", a / b)
        print("The floordivision of ", a, "and", b, "is", a // b)
        print("The modulus of ", a, "and", b, "is", a % b)
    print("The exponentation of ", a, "and", b, "is", a ** b)


def activity6():
    print(PINK + "--- Activity 6: eval() and type() ---" + RESET)
    print("Type a number like 5 or 2.5")
    text = input(PURPLE + "Enter a number ---> " + RESET)
    while is_number(text) == False:
        print(RED + "That is not a number. Try again." + RESET)
        text = input(PURPLE + "Enter a number ---> " + RESET)
    x = eval(text)
    total = x + 8
    print(type(x))
    print("x + 8 =", total)


def activity6_online():
    print(PINK + "--- Activity 6 (online class): input() and print() ---" + RESET)
    name = input(PURPLE + "What is your name ? --> " + RESET)
    print("Hi, ", name, ", how are you doing today?")


def activity7():
    print(PINK + "--- Activity 7: Assignment operators ---" + RESET)
    print("Numbers 1-7 are added, number 8 is multiplied, numbers 9-10 are subtracted.")
    total = 0
    i = 1
    while i <= 10:
        n = get_number("Enter a number ---> ")
        if i <= 7:
            total = total + n
        elif i == 8:
            total = total * n
        else:
            total = total - n
        i += 1
    print("The sum is", total)


def activity8():
    print(PINK + "--- Activity 8: += with strings ---" + RESET)
    hobbies = ""   # blank string

    h = input(PURPLE + "What are your hobbies ---> " + RESET)
    hobbies += h + ","

    h = input(PURPLE + "What else ---> " + RESET)
    hobbies += h + ","

    h = input(PURPLE + "What else ---> " + RESET)
    hobbies += h + ","

    print("So, my hobbies are", hobbies)


def activity12():
    print(PINK + "--- Activity 12: Login with getpass ---" + RESET)
    print(GREEN + "Hint: the username and password are in the example code." + RESET)
    username = 'chrizzy'
    password = 'stevenuniverse1'

    u = input(PURPLE + "Input Username ----> " + RESET)
    p = getpass.getpass("Input Password ----> ")

    if username == u and p == password:
        print(GREEN + "ACCESS GRANTED" + RESET)
    else:
        print(RED + "ACCESS DENIED" + RESET)


def activity17():
    print(PINK + "--- Activity 17: for loop with end ---" + RESET)
    for y in range(1, 16, 1):
        print(y, end=" - ")
    print()


def activity18():
    print(PINK + "--- Activity 18: Nested for loop ---" + RESET)
    for a in range(10, 0, -1):
        for b in range(1, 11, 1):
            print(b, end=" ")
        print("im here", end=" ---> ")
    print()


def activity20():
    print(PINK + "--- Activity 20: Login loop with getpass ---" + RESET)
    print(GREEN + "Hint: the username and password are in the example code." + RESET)
    u = "tinlemer"
    p = "meow1234"

    isLoggedIn = False   # trigger

    while isLoggedIn == False:
        username = input(PURPLE + "Username: " + RESET)
        password = getpass.getpass("Password: ")

        if username == u and password == p:
            print(GREEN + "Login Successful" + RESET)
            isLoggedIn = True
        else:
            print(RED + "Login Failed" + RESET)


def code_challenge4():
    print(PINK + "--- Code Challenge 4: Star triangle and number triangle ---" + RESET)
    for x in range(10, 0, -1):
        for y in range(0, x):
            print('*', end=' ')
        print(' ')

    for c in range(1, 6, 1):
        for d in range(1, c):
            print(c, end=' ')
        print(c)


def code_challenge5():
    print(PINK + "--- Code Challenge 5: X pattern ---" + RESET)
    size = get_size("input size of x (1 to 15): ", 15)
    for x in range(size):
        for y in range(size):
            if x == y or x + y == size - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


def activity23():
    print(PINK + "--- Activity 23: Anime lists ---" + RESET)
    shonen = []
    isekai = []
    fantasy = []
    adventure = []
    thriller = []
    names = ["", "Shonen", "Isekai", "Fantasy", "Adventure", "Thriller"]
    genres = [[], shonen, isekai, fantasy, adventure, thriller]

    while True:
        ans = yes_or_no("Do you watch or read any anime? yes / no ---> ")

        if ans == True:
            print("What kind of anime do you watch or read --->")
            print("1 shonen\n2 isekai\n3 fantasy\n4 adventure\n5 thriller")
            choice = get_whole_number("Input --> ")

            if choice >= 1 and choice <= 5:
                anime_list = genres[choice]
                print("Genre:", names[choice])
                title = input(PURPLE + "Please input the title of the anime ---> " + RESET)
                anime_list.append(title)
                print("List of", names[choice] + ":")
                print(anime_list)

                con = yes_or_no("Do you wish to continue? yes/no ")
                if con == True:
                    continue

                rem = yes_or_no("Do you want to remove something? yes/no ")
                if rem == True:
                    title = input(PURPLE + "Enter the anime that you want to remove: " + RESET)
                    if title in anime_list:
                        anime_list.remove(title)
                    else:
                        print(RED + "That title is not in the list." + RESET)
                    print(anime_list)
                else:
                    break
            else:
                print(RED + "INVALID choice" + RESET)

        else:
            break


def activity9():
    print(PINK + "--- Activity 9: Relational Operators ---" + RESET)
    x = get_whole_number("Enter x: ")
    y = get_whole_number("Enter y: ")
    text1 = input(PURPLE + "Enter the first text: " + RESET)
    text2 = input(PURPLE + "Enter the second text: " + RESET)
    print(x, ">", y, "=", x > y)
    print(x, "<", y, "=", x < y)
    print(x, ">=", y, "=", x >= y)
    print(x, "<=", y, "=", x <= y)
    print(x, "==", y, "=", x == y)
    print(text1, "==", text2, "=", text1 == text2)
    print(text1, "!=", text2, "=", text1 != text2)


def activity10():
    print(PINK + "--- Activity 10: Logical operators ---" + RESET)
    a = get_whole_number("Enter a: ")
    b = get_whole_number("Enter b: ")
    c = get_whole_number("Enter c: ")
    print("a > b or c < a                    ->", a > b or c < a)
    print("a > b or c < a and c == b         ->", a > b or c < a and c == b)
    print("not (a > b or c < a and c == b)   ->", not (a > b or c < a and c == b))


def activity11():
    print(PINK + "--- Activity 11: Login (if / else) ---" + RESET)
    print(GREEN + "(For testing: username is chrizzy, password is stevenuniverse1)" + RESET)
    username = "chrizzy"
    password = "stevenuniverse1"

    u = input(PURPLE + "Input Username ----> " + RESET)
    p = input(PURPLE + "Input Password ----> " + RESET)

    if username == u and p == password:
        print(GREEN + "ACCESS GRANTED" + RESET)
    else:
        print(RED + "ACCESS DENIED" + RESET)


def activity13():
    print(PINK + "--- Activity 13: Age Brackets (if / elif / else) ---" + RESET)
    age = get_whole_number("Input AGE ---> ")

    if age >= 1 and age <= 5:
        print("INFANT")
    elif age >= 6 and age <= 12:
        print("KID")
    elif age >= 13 and age <= 19:
        print("TEENAGER")
    elif age >= 20 and age <= 29:
        print("EARLY ADULTHOOD")
    elif age >= 30 and age <= 45:
        print("ADULT")
    elif age >= 46 and age <= 59:
        print("ADVANCE ADULT")
    elif age >= 60 and age <= 150:
        print("SENIOR")
    else:
        print(RED + "INVALID" + RESET)


def activity14():
    print(PINK + "--- Activity 14: Loan Interest (nested if) ---" + RESET)
    age = get_whole_number("Enter your age    >   ")
    is_employed = yes_or_no("Are you currently employed (yes / no) ")
    credit_score = get_whole_number("Enter your current credit score ---->     ")
    annual_income = get_whole_number("How much is your annual income ---->  ")
    has_collateral = yes_or_no("Do you have any collateral (yes / no) ---> ")

    base_interest_rate = 0.0

    if age >= 21 and is_employed:
        print(GREEN + "Applicant pass baseline requirement" + RESET)
        if credit_score >= 750:  # tier 1
            print("You have high credit score")
            if annual_income >= 10000 and has_collateral:
                base_interest_rate = 4.5
                print(GREEN + "You meet the income and collateral requirements" + RESET)
            else:
                base_interest_rate = 5.0
            print("Your interest rate is", base_interest_rate)
        elif credit_score >= 650:  # tier 2
            base_interest_rate = 6.5
            print("Your interest rate is", base_interest_rate)
        else:
            base_interest_rate = 8.0
            print("Your interest rate is", base_interest_rate)
    else:
        print(RED + "Applicant does not meet the baseline requirements" + RESET)


def activity15():
    print(PINK + "--- Activity 15: for loop with range() ---" + RESET)
    for bilang in range(15):
        print("im washing dirty clothes right now")
    name = input(PURPLE + "HI, what is your name? " + RESET)
    print("Nice to meet you,", name)
    print("clothes cleaning is done now")


def activity16():
    print(PINK + "--- Activity 16: for loop with start, stop and step ---" + RESET)
    for bilang in range(1, 11, 1):
        print(bilang)


def activity19():
    print(PINK + "--- Activity 19: Nested while (star triangle) ---" + RESET)
    rows = get_size("How many rows? (1 to 30) ", 30)
    x = 1
    while x <= rows:
        y = 1
        while y <= x:
            print("*", end=" ")
            y += 1
        print(" - yeheyyy")
        x += 1


def activity21():
    print(PINK + "--- Activity 21: while loop with a flag ---" + RESET)
    total = 0

    tuloy = True

    while tuloy == True:
        x = get_whole_number("Please enter a number (0 to stop): ")

        if x == 0:
            print(GREEN + "Loop is terminated." + RESET)
            print("Total of all number is, ", total)
            tuloy = False

        else:
            print("Continue the loop.")
            total += x
            print("Current total is: ", total)


def activity22():
    print(PINK + "--- Activity 22: Lists (fruit basket) ---" + RESET)
    fruit_basket = ["lipute", "longgan", "atis", "sampalok", "mansanas", "passion fruit", "duhat", "koimito"]
    print(fruit_basket)

    fruit_basket.append("katmon")
    fruit_basket.append("mabolo")
    fruit_basket.append("labon labon")
    fruit_basket.append("chico")
    fruit_basket.append("tyesa")
    print(fruit_basket)

    fruit_basket.insert(1, "pili")
    print(fruit_basket)

    # removal or deletion of items within a list
    fruit_basket.pop(0)
    print(fruit_basket)

    fruit_basket.remove("sampalok")
    print(fruit_basket)

    # list slicing
    print(fruit_basket[6])
    print(fruit_basket[0])
    print(fruit_basket[-1])
    print(fruit_basket[0:5])


def activity24():
    print(PINK + "--- Activity 24: Jeepney Simulator ---" + RESET)
    route = ["Terminal", "Perez park", "Pacific Mall"]
    passengers = []
    SEATS = 6
    FARE = 13
    total = 0
    riding = True

    while riding == True:
        print("\nSakay:", passengers)
        print(len(passengers), "of", SEATS, "seats")
        print("1 Sakay   2 Priority seat   3 Para po")
        print("4 Baba sa pinto   5 Baba sa harap")
        print("6 Seat check    7 Balikan   8 Exit")
        choice = input(PURPLE + "Choice:  " + RESET)

        if choice == "1":
            if len(passengers) == SEATS:
                print(RED + "Puno na!" + RESET)
            else:
                name = input(PURPLE + "Name:  " + RESET)
                passengers.append(name)
                total = total + FARE
                print(name, "boarded at the back")

        elif choice == "2":
            if len(passengers) == SEATS:
                print(RED + "Puno na!" + RESET)
            else:
                name = input(PURPLE + "Name:  " + RESET)
                passengers.insert(0, name)
                total = total + FARE
                print(name, "took the priority seat")

        elif choice == "3":
            name = input(PURPLE + "Who is getting off? " + RESET)
            if name in passengers:
                passengers.remove(name)
                print(name, "got off, Ingat")
            else:
                print(RED + name + " is not on this jeep" + RESET)

        elif choice == "4":
            if len(passengers) == 0:
                print(RED + "The jeep is empty" + RESET)
            else:
                left = passengers.pop()
                print(left, "got off at the door")

        elif choice == "5":
            if len(passengers) == 0:
                print(RED + "The jeep is empty" + RESET)
            else:
                front = passengers.pop(0)
                print(front, "got off at the front")

        elif choice == "6":
            if len(passengers) == 0:
                print("No passengers yet.")
            i = 0
            while i < len(passengers):
                print("Seat", i + 1, passengers[i])
                i += 1

        elif choice == "7":
            route.reverse()
            print("Route:", route)

        elif choice == "8":
            print("Total fare today:", total)
            riding = False

        else:
            print(RED + "Invalid choice." + RESET)


def activity25():
    print(PINK + "--- Activity 25: Functions (def / return) ---" + RESET)
    taga_triangle(9)
    taga_triangle(7)
    taga_triangle(12)
    taga_triangle(5)

    print(my_sum(30, 2))
    print(my_sum(14, 3) * 100)

    print("-" * 60)

    box(5)
    box(20)

    print("-" * 60)

    print(my_factorial(4))


def activity26():
    print(PINK + "--- Activity 26: Function Mini Menu ---" + RESET)
    running = True
    while running == True:
        print("\n MINI MENU ")
        print(" Select an option: ")
        print(" 1 - Triangle ")
        print(" 2 - Sum ")
        print(" 3 - Box ")
        print(" 4 - Factorial ")
        print(" 5 - EXIT ")
        choose = input(PURPLE + " Which one ---> " + RESET)

        if choose == "1":
            print("Triangle")
            size = get_size(" Enter size of the triangle (1 to 50) ", 50)
            taga_triangle(size)

        elif choose == "2":
            print("Sum")
            n1 = get_whole_number(" number 1 --> ")
            n2 = get_whole_number(" number 2 --> ")
            print(f" The sum of {n1} and {n2} is {my_sum(n1, n2)}")

        elif choose == "3":
            print("Box")
            size = get_size(" Enter size of the box (1 to 30) ", 30)
            box(size)

        elif choose == "4":
            print("Factorial")
            n = get_size(" Input any number (1 to 500) ---> ", 500)
            print(f" The Factorial of {n} is {my_factorial(n)}")

        elif choose == "5":
            print(" SYSTEM EXIT ")
            running = False

        else:
            print(RED + " INVALID CHOICE" + RESET)



#  TOPIC SUBMENUS  (1 DEFINITION, 2 EXAMPLES, 3 TRY, 4 BACK TO MAIN MENU)
def topic_header(title):
    print(PINK + "\n==================================================" + RESET)
    print(PINK + "   " + title + RESET)
    print(PINK + "==================================================" + RESET)


def print_topic():
    running = True
    while running == True:
        topic_header("PRINT STATEMENTS")
        print(PURPLE + "1." + RESET + " DEFINITION")
        print(PURPLE + "2." + RESET + " EXAMPLES")
        print(PURPLE + "3." + RESET + " TRY")
        print(RED + "4." + RESET + " BACK TO MAIN MENU")
        choice = input(PURPLE + "\nPick an option: " + RESET)

        if choice == "1":
            about_print()
            pause()
        elif choice == "2":
            examples_print()
            pause()
        elif choice == "3":
            try_print()
        elif choice == "4":
            running = False
        else:
            print(RED + "Invalid choice. Please type 1, 2, 3 or 4." + RESET)


def convert_escapes(text):
    result = ""
    i = 0
    while i < len(text):
        if text[i] == "\\" and i + 1 < len(text):
            nxt = text[i + 1]
            if nxt == "n":
                result = result + "\n"
                i += 2
            elif nxt == "t":
                result = result + "\t"
                i += 2
            elif nxt == "r":
                result = result + "\r"
                i += 2
            elif nxt == "b":
                result = result + "\b"
                i += 2
            elif nxt == "\\":
                result = result + "\\"
                i += 2
            elif nxt == "'":
                result = result + "'"
                i += 2
            elif nxt == "\"":
                result = result + "\""
                i += 2
            else:
                result = result + text[i]
                i += 1
        else:
            result = result + text[i]
            i += 1
    return result


def try_own_escape():
    print(PINK + "--- Try: type your own text with an escape sequence ---" + RESET)
    print("REMEMBER: a backslash \\ is different from a slash /")
    print("Type a sentence with \\n, \\t or \\\\ in it. Example: Hello\\nWorld")
    text = input(PURPLE + "| INPUT:  " + RESET)
    print(GREEN + "| OUTPUT:" + RESET)
    print(convert_escapes(text))


def escape_topic():
    running = True
    while running == True:
        topic_header("ESCAPE SEQUENCES")
        print(PURPLE + "1." + RESET + " DEFINITION")
        print(PURPLE + "2." + RESET + " EXAMPLES")
        print(PURPLE + "3." + RESET + " TRY")
        print(RED + "4." + RESET + " BACK TO MAIN MENU")
        choice = input(PURPLE + "\nPick an option: " + RESET)

        if choice == "1":
            about_escape()
            pause()
        elif choice == "2":
            examples_escape()
            pause()
        elif choice == "3":
            try_escape()
        elif choice == "4":
            running = False
        else:
            print(RED + "Invalid choice. Please type 1, 2, 3 or 4." + RESET)


def variables_topic():
    running = True
    while running == True:
        topic_header("VARIABLES & DATA TYPES")
        print(PURPLE + "1." + RESET + " DEFINITION")
        print(PURPLE + "2." + RESET + " EXAMPLES")
        print(PURPLE + "3." + RESET + " TRY")
        print(RED + "4." + RESET + " BACK TO MAIN MENU")
        choice = input(PURPLE + "\nPick an option: " + RESET)

        if choice == "1":
            about_variables()
            pause()
        elif choice == "2":
            examples_variables()
            pause()
        elif choice == "3":
            try_variables()
        elif choice == "4":
            running = False
        else:
            print(RED + "Invalid choice. Please type 1, 2, 3 or 4." + RESET)


def operators_topic():
    running = True
    while running == True:
        topic_header("OPERATORS")
        print(PURPLE + "1." + RESET + " DEFINITION")
        print(PURPLE + "2." + RESET + " EXAMPLES")
        print(PURPLE + "3." + RESET + " TRY")
        print(RED + "4." + RESET + " BACK TO MAIN MENU")
        choice = input(PURPLE + "\nPick an option: " + RESET)

        if choice == "1":
            about_operators()
            pause()
        elif choice == "2":
            examples_operators()
            pause()
        elif choice == "3":
            try_operators()
        elif choice == "4":
            running = False
        else:
            print(RED + "Invalid choice. Please type 1, 2, 3 or 4." + RESET)


def conditionals_topic():
    running = True
    while running == True:
        topic_header("CONDITIONALS")
        print(PURPLE + "1." + RESET + " DEFINITION")
        print(PURPLE + "2." + RESET + " EXAMPLES")
        print(PURPLE + "3." + RESET + " TRY")
        print(RED + "4." + RESET + " BACK TO MAIN MENU")
        choice = input(PURPLE + "\nPick an option: " + RESET)

        if choice == "1":
            about_conditionals()
            pause()
        elif choice == "2":
            examples_conditionals()
            pause()
        elif choice == "3":
            try_conditionals()
        elif choice == "4":
            running = False
        else:
            print(RED + "Invalid choice. Please type 1, 2, 3 or 4." + RESET)


def loops_topic():
    running = True
    while running == True:
        topic_header("LOOPS")
        print(PURPLE + "1." + RESET + " DEFINITION")
        print(PURPLE + "2." + RESET + " EXAMPLES")
        print(PURPLE + "3." + RESET + " TRY")
        print(RED + "4." + RESET + " BACK TO MAIN MENU")
        choice = input(PURPLE + "\nPick an option: " + RESET)

        if choice == "1":
            about_loops()
            pause()
        elif choice == "2":
            examples_loops()
            pause()
        elif choice == "3":
            try_loops()
        elif choice == "4":
            running = False
        else:
            print(RED + "Invalid choice. Please type 1, 2, 3 or 4." + RESET)


def lists_topic():
    running = True
    while running == True:
        topic_header("LISTS")
        print(PURPLE + "1." + RESET + " DEFINITION")
        print(PURPLE + "2." + RESET + " EXAMPLES")
        print(PURPLE + "3." + RESET + " TRY")
        print(RED + "4." + RESET + " BACK TO MAIN MENU")
        choice = input(PURPLE + "\nPick an option: " + RESET)

        if choice == "1":
            about_lists()
            pause()
        elif choice == "2":
            examples_lists()
            pause()
        elif choice == "3":
            try_lists()
        elif choice == "4":
            running = False
        else:
            print(RED + "Invalid choice. Please type 1, 2, 3 or 4." + RESET)


def functions_topic():
    running = True
    while running == True:
        topic_header("FUNCTIONS")
        print(PURPLE + "1." + RESET + " DEFINITION")
        print(PURPLE + "2." + RESET + " EXAMPLES")
        print(PURPLE + "3." + RESET + " TRY")
        print(RED + "4." + RESET + " BACK TO MAIN MENU")
        choice = input(PURPLE + "\nPick an option: " + RESET)

        if choice == "1":
            about_functions()
            pause()
        elif choice == "2":
            examples_functions()
            pause()
        elif choice == "3":
            try_functions()
        elif choice == "4":
            running = False
        else:
            print(RED + "Invalid choice. Please type 1, 2, 3 or 4." + RESET)


captured_output = []
back_words = ["0", "back", "Back", "BACK", "exit", "Exit", "EXIT"]


def my_print(*items, sep=" ", end="\n"):
    # used instead of print() while checking your code, so the output can be compared
    text = ""
    i = 0
    while i < len(items):
        if i > 0:
            text = text + sep
        text = text + f"{items[i]}"
        i += 1
    captured_output.append(text + end)
    if len(captured_output) > 300:
        raise Exception("Too much output. Does your loop ever stop?")


def lines_to_text(lines):
    text = ""
    i = 0
    while i < len(lines):
        text = text + lines[i] + "\n"
        i += 1
    return text


def contains_text(code, word):
    i = 0
    while i + len(word) <= len(code):
        if code[i:i + len(word)] == word:
            return True
        i += 1
    return False


def box_line_top(width):
    line = ""
    x = 0
    while x < width:
        line = line + "-"
        x += 1
    print(PINK + line + RESET)


def box_text(text, width):
    spaces = ""
    x = 0
    while x < width - 4 - len(text):
        spaces = spaces + " "
        x += 1
    print(PINK + "| " + RESET + text + spaces + PINK + " |" + RESET)


def print_try_box(lines):
    # draws a box around the lines, as wide as the longest line
    width = 52
    i = 0
    while i < len(lines):
        if len(lines[i]) + 4 > width:
            width = len(lines[i]) + 4
        i += 1
    print("")
    box_line_top(width)
    i = 0
    while i < len(lines):
        box_text(lines[i], width)
        i += 1
    box_line_top(width)


def show_output():
    print(PURPLE + "\nOutput:" + RESET)
    if len(captured_output) == 0:
        print(PINK + "      (nothing)" + RESET)
    i = 0
    while i < len(captured_output):
        print(PINK + "      " + captured_output[i] + RESET, end="")
        i += 1


def check_practice(lines, needs, needs_any):
    code = lines_to_text(lines)

    while len(captured_output) > 0:
        captured_output.pop()

    scope = {"print": my_print}
    try:
        exec(code, scope)
    except KeyboardInterrupt:
        print(RED + "\nStopped! Your code never finished. Check that your counter changes inside the loop." + RESET)
        return False
    except Exception as e:
        print(RED + "\nPython found a problem:", e, RESET)
        return False

    show_output()

    i = 0
    while i < len(needs):
        if contains_text(code, needs[i]) == False:
            print(RED + "\nYour code runs, but please use:", need_name(needs[i]), RESET)
            return False
        i += 1

    if len(needs_any) > 0:
        found = False
        i = 0
        while i < len(needs_any):
            if contains_text(code, needs_any[i]) == True:
                found = True
            i += 1
        if found == False:
            print(RED + "\nYour code runs, but please use one of these:", needs_any, RESET)
            return False

    return True


def need_name(word):
    if word == ",":
        return "a comma ( , )"
    return word


def run_practice(title, example_code, example_output, needs, needs_any, one_line):
    # title looks like "PRINT STATEMENTS - Task 1 of 2: Print a message"
    short = ""
    i = 0
    while i < len(title) and title[i] != ":":
        short = short + title[i]
        i += 1
    topic_header("TRY: " + short)


    box = ["Now you try it! Follow the example format:", ""]
    i = 0
    while i < len(example_code):
        box.append(">>> " + example_code[i])
        i += 1
    i = 0
    while i < len(example_output):
        box.append("    " + example_output[i])
        i += 1
    box.append("")
    if len(needs) > 0:
        text = ""
        i = 0
        while i < len(needs):
            if i > 0:
                text = text + ", "
            text = text + need_name(needs[i])
            i += 1
        box.append("Use: " + text)
    if len(needs_any) > 0:
        text = ""
        i = 0
        while i < len(needs_any):
            if i > 0:
                text = text + " or "
            text = text + needs_any[i]
            i += 1
        box.append("Use: " + text)
    print_try_box(box)

    if one_line == True:
        print(GREEN + "Type your own code, then press Enter to run it." + RESET)
    else:
        print(GREEN + "Type your own code line by line (indent with 4 spaces)." + RESET)
        print(GREEN + "Press Enter on an EMPTY line to run it." + RESET)
    print(GREEN + "Type 0 to go back." + RESET)
    print("")

    done = False
    result = ""
    while done == False:
        lines = []
        going_back = False
        typing = True
        while typing == True:
            line = input(PINK + "| " + RESET + PURPLE + ">>> " + RESET)
            if line in back_words:
                going_back = True
                typing = False
            elif line == "":
                if len(lines) > 0:
                    typing = False
            else:
                lines.append(line)
                if one_line == True:
                    typing = False

        if going_back == True:
            print(GREEN + "Going back..." + RESET)
            result = "back"
            done = True
        elif check_practice(lines, needs, needs_any) == True:
            print(GREEN + "\nYou did it! Great job!" + RESET)
            done = True
        else:
            print(GREEN + "\nTry again, or type 0 to go back." + RESET)
            print("")
    return result


def go_next():
    return yes_or_no("\nDo you wish to continue? yes/no - ")


def task_print_1():
    return run_practice(
        "PRINT STATEMENTS - Task 1 of 2: Print a message",
        ["print(\"Good morning\")"],
        ["Good morning"],
        ["print"],
        [],
        True)


def task_print_2():
    return run_practice(
        "PRINT STATEMENTS - Task 2 of 2: Print a text and a number",
        ["print(\"Score:\", 90)"],
        ["Score: 90"],
        [","],
        [],
        True)


def try_print():
    if task_print_1() == "back":
        return
    if go_next() == False:
        return
    if task_print_2() == "back":
        return
    pause()


def task_variables_1():
    return run_practice(
        "VARIABLES & DATA TYPES - Task 1 of 2: Create a variable",
        ["score = 90", "print(score)"],
        ["90"],
        ["age", "="],
        [],
        False)


def task_variables_2():
    return run_practice(
        "VARIABLES & DATA TYPES - Task 2 of 2: Find the data type",
        ["name = \"Ana\"", "print(type(name))"],
        ["<class 'str'>"],
        ["price", "type"],
        [],
        False)


def try_variables():
    if task_variables_1() == "back":
        return
    if go_next() == False:
        return
    if task_variables_2() == "back":
        return
    pause()


def task_escape_1():
    return run_practice(
        "ESCAPE SEQUENCES - Task 1 of 3: New line (\\n)",
        ["print(\"Line 1\\nLine 2\")"],
        ["Line 1", "Line 2"],
        ["\\n"],
        [],
        True)


def task_escape_2():
    return run_practice(
        "ESCAPE SEQUENCES - Task 2 of 3: Tab (\\t)",
        ["print(\"A\\tB\")"],
        ["A\tB"],
        ["\\t"],
        [],
        True)


def task_escape_3():
    return run_practice(
        "ESCAPE SEQUENCES - Task 3 of 3: Backslash (\\\\)",
        ["print(\"D:\\\\Games\")"],
        ["D:\\Games"],
        ["\\\\"],
        [],
        True)


def try_escape():
    if task_escape_1() == "back":
        return
    if go_next() == False:
        return
    if task_escape_2() == "back":
        return
    if go_next() == False:
        return
    if task_escape_3() == "back":
        return
    pause()


def task_operators_1():
    return run_practice(
        "OPERATORS - Task 1 of 3: Add two numbers",
        ["print(10 + 5)"],
        ["15"],
        ["+"],
        [],
        True)


def task_operators_2():
    return run_practice(
        "OPERATORS - Task 2 of 3: Floor division and modulus",
        ["print(17 // 5)", "print(17 % 5)"],
        ["3", "2"],
        ["//", "%"],
        [],
        False)


def task_operators_3():
    return run_practice(
        "OPERATORS - Task 3 of 3: Logical operator",
        ["print(3 > 1 or 2 > 5)"],
        ["True"],
        ["and"],
        [],
        True)


def try_operators():
    if task_operators_1() == "back":
        return
    if go_next() == False:
        return
    if task_operators_2() == "back":
        return
    if go_next() == False:
        return
    if task_operators_3() == "back":
        return
    pause()


def task_conditionals_1():
    return run_practice(
        "CONDITIONALS - Task 1 of 2: if / else",
        ["temp = 35", "if temp >= 30:", "    print(\"HOT\")", "else:", "    print(\"COOL\")"],
        ["HOT"],
        ["if", "else"],
        [],
        False)


def task_conditionals_2():
    return run_practice(
        "CONDITIONALS - Task 2 of 2: if / elif / else",
        ["n = 0", "if n > 0:", "    print(\"POSITIVE\")", "elif n < 0:", "    print(\"NEGATIVE\")", "else:", "    print(\"ZERO\")"],
        ["ZERO"],
        ["elif"],
        [],
        False)


def try_conditionals():
    if task_conditionals_1() == "back":
        return
    if go_next() == False:
        return
    if task_conditionals_2() == "back":
        return
    pause()


def task_loops_1():
    return run_practice(
        "LOOPS - Task 1 of 2: Count from 1 to 5",
        ["i = 1", "while i <= 3:", "    print(i)", "    i += 1"],
        ["1", "2", "3"],
        [],
        ["while", "for"],
        False)


def task_loops_2():
    return run_practice(
        "LOOPS - Task 2 of 2: Star triangle",
        ["i = 1", "while i <= 3:", "    print(\"#\" * i)", "    i += 1"],
        ["#", "##", "###"],
        [],
        ["while", "for"],
        False)


def try_loops():
    if task_loops_1() == "back":
        return
    if go_next() == False:
        return
    if task_loops_2() == "back":
        return
    pause()


def task_lists_1():
    return run_practice(
        "LISTS - Task 1 of 3: append()",
        ["nums = [1, 2]", "nums.append(3)", "print(nums)"],
        ["[1, 2, 3]"],
        [".append"],
        [],
        False)


def task_lists_2():
    return run_practice(
        "LISTS - Task 2 of 3: insert()",
        ["nums = [1, 3]", "nums.insert(1, 2)", "print(nums)"],
        ["[1, 2, 3]"],
        [".insert"],
        [],
        False)


def task_lists_3():
    return run_practice(
        "LISTS - Task 3 of 3: remove()",
        ["nums = [1, 2, 3]", "nums.remove(2)", "print(nums)"],
        ["[1, 3]"],
        [".remove"],
        [],
        False)


def try_lists():
    if task_lists_1() == "back":
        return
    if go_next() == False:
        return
    if task_lists_2() == "back":
        return
    if go_next() == False:
        return
    if task_lists_3() == "back":
        return
    pause()


def task_functions_1():
    return run_practice(
        "FUNCTIONS - Task 1 of 2: Function with return",
        ["def double(n):", "    return n * 2", "print(double(5))"],
        ["10"],
        ["def", "return"],
        [],
        False)


def task_functions_2():
    return run_practice(
        "FUNCTIONS - Task 2 of 2: Function that prints",
        ["def shout(word):", "    print(word + \"!!\")", "shout(\"hey\")"],
        ["hey!!"],
        ["def"],
        [],
        False)


def try_functions():
    if task_functions_1() == "back":
        return
    if go_next() == False:
        return
    if task_functions_2() == "back":
        return
    pause()



#  RUN YOUR OWN PROGRAM
def run_your_own_program():
    running = True
    while running == True:
        print(PINK + "\n==================================================" + RESET)
        print(PINK + "   RUN YOUR OWN PROGRAM" + RESET)
        print(PINK + "==================================================" + RESET)
        print("Type your Python code, one line at a time.")
        print("Press Enter on an EMPTY line TWICE to run it.")
        print("Type back on its own line to return to the main menu.\n")

        lines = []
        typing = True
        while typing == True:
            line = input(PURPLE + ">>> " + RESET)
            if line == "back" or line == "Back" or line == "BACK":
                typing = False
                running = False
            elif line == "" and len(lines) > 0 and lines[-1] == "":
                typing = False
            else:
                lines.append(line)

        if running == True:
            code = ""
            i = 0
            while i < len(lines):
                code = code + lines[i] + "\n"
                i += 1

            has_code = False
            i = 0
            while i < len(lines):
                if lines[i] != "":
                    has_code = True
                i += 1

            if has_code == False:
                print(RED + "\nYou didn't type any code!" + RESET)
            else:
                print(GREEN + "\n--- OUTPUT ---" + RESET)
                try:
                    exec(code, {})
                except Exception as e:
                    print(RED + "Error in your code:", e, RESET)
                print(GREEN + "--- END OUTPUT ---" + RESET)

            again = yes_or_no("\nRun another program? (yes/no) ")
            if again == False:
                running = False


#  MAIN MENU
def main_menu():
    running = True
    while running == True:
        print(PINK + "\n=======================================================" + RESET)
        print(PINK + "   PYTHON FUNDAMENTALS - INTERACTIVE MENU PROGRAM" + RESET)
        print(GREEN + "   ITCS102 Final Project" + RESET)
        print(GREEN + "   Christin C. Merle | 026A-14443" + RESET)
        print(PINK + "=======================================================" + RESET)
        print(PURPLE + "1." + RESET + " Print Statements")
        print(PURPLE + "2." + RESET + " Variables & Data Types")
        print(PURPLE + "3." + RESET + " Escape Sequences")
        print(PURPLE + "4." + RESET + " Operators")
        print(PURPLE + "5." + RESET + " Conditionals")
        print(PURPLE + "6." + RESET + " Loops")
        print(PURPLE + "7." + RESET + " Lists")
        print(PURPLE + "8." + RESET + " Functions")
        print(PURPLE + "9." + RESET + " Run Your Own Program")
        print(RED + "0." + RESET + " Exit")
        print(PINK + "=======================================================" + RESET)
        choice = input(PURPLE + "Enter your choice (0-9): " + RESET)

        if choice == "1":
            print_topic()
        elif choice == "2":
            variables_topic()
        elif choice == "3":
            escape_topic()
        elif choice == "4":
            operators_topic()
        elif choice == "5":
            conditionals_topic()
        elif choice == "6":
            loops_topic()
        elif choice == "7":
            lists_topic()
        elif choice == "8":
            functions_topic()
        elif choice == "9":
            run_your_own_program()
        elif choice == "0":
            print(PINK + "\nThank you for using the program. Goodbye!" + RESET)
            running = False
        else:
            print(RED + "\nInvalid choice. Please type a number from 0 to 9." + RESET)


main_menu()
