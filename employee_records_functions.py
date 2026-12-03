# Hashim Saqib
# IT410 - Functions Assignment

LETTERS = "abcdefghijklmnopqrstuvwxyz"
DIGITS = "0123456789"
MAX_EMPLOYEES = 5

NAME_BAD = ["!", '"', "@", "#", "$", "%", "^", "&", "*", "(", ")", "_", "=", "+",
            ",", "<", ">", "/", "?", ";", ":", "[", "]", "{", "}", "\\"]
EMAIL_BAD = ["!", '"', "'", "#", "$", "%", "^", "&", "*", "(", ")", "=", "+",
             ",", "<", ">", "/", "?", ";", ":", "[", "]", "{", "}", "\\"]
ADDRESS_BAD = ["!", '"', "'", "@", "$", "%", "^", "&", "*", "_", "=", "+",
               "<", ">", "?", ";", ":", "[", "]", "{", "}"]


def has_bad_chars(text, bad_chars):
    for ch in bad_chars:
        if ch in text:
            return True
    return False


def mostly_valid(text, numbers_ok):
    count = 0
    for ch in text:
        if ch.lower() in LETTERS:
            count += 1
        elif numbers_ok and ch in DIGITS:
            count += 1
    return count > len(text) / 2


def all_digits(text):
    for ch in text:
        if ch not in DIGITS:
            return False
    return True


def get_id():
    while True:
        emp_id = input("Enter the Employee ID: ").strip()
        if emp_id == "":
            print("Error: Employee ID is required. Please try again.")
        elif len(emp_id) > 7:
            print("Error: Employee ID must be 7 or fewer digits. Please try again.")
        elif not all_digits(emp_id):
            print("Error: Employee ID must be a number. Please try again.")
        else:
            return emp_id


def get_name():
    while True:
        name = input("Enter the employee's name: ").strip()
        if name == "":
            print("Error: Employee name is required. Please try again.")
        elif has_bad_chars(name, NAME_BAD):
            print("Error: Name contains characters that are not allowed. Please try again.")
        elif not mostly_valid(name, False):
            print("Error: Name must be mostly letters. Please try again.")
        else:
            return name


def get_email():
    while True:
        email = input("Enter the employee's email address: ").strip()
        if email == "":
            print("Error: Email address is required. Please try again.")
        elif has_bad_chars(email, EMAIL_BAD):
            print("Error: Email contains characters that are not allowed. Please try again.")
        elif "@" not in email:
            print("Error: Email address must contain an @ sign. Please try again.")
        elif not mostly_valid(email, True):
            print("Error: Email must be mostly letters and numbers. Please try again.")
        else:
            return email


def get_address():
    while True:
        address = input("Enter the employee's address (press Enter to skip): ").strip()
        if address == "":
            return "Not provided"
        elif has_bad_chars(address, ADDRESS_BAD):
            print("Error: Address contains characters that are not allowed. Please try again.")
        elif not mostly_valid(address, True):
            print("Error: Address must be mostly letters and numbers. Please try again.")
        else:
            return address


def print_greeting(emp):
    msg = "Hello, " + emp["name"] + ". Your Employee ID is " + emp["employee_id"]
    msg += ", and your email address is " + emp["email"] + "."
    if emp["address"] == "Not provided":
        msg += " You did not provide an address."
    else:
        msg += " Your address is " + emp["address"] + "."
    print(msg)


def collect_employees():
    employees = []
    while len(employees) < MAX_EMPLOYEES:
        print("\nEnter information for employee #" + str(len(employees) + 1))
        emp = {
            "employee_id": get_id(),
            "name": get_name(),
            "email": get_email(),
            "address": get_address(),
        }
        employees.append(emp)
        print_greeting(emp)

        if len(employees) < MAX_EMPLOYEES:
            again = input("Would you like to add another employee? (yes/no) ").strip().lower()
            if again != "yes":
                break
    return employees


all_employees = collect_employees()
print("\nEmployee records:")
print(all_employees)
