print("---- Profile Card Program --")
CARD_WIDTH = 40  # every line of the card is exactly 40 characters

#-- make_greeting() function. --#
def make_greeting(name):
    #-- Return greeting sentences to the screen. --#
    return(f"Hello, {name}! Welcome to Python.")
    
#-- calculate_age() function. --#
def calculate_age(birth_year, current_year):
    #-- Return age by subtracting birth_year from current_year. --#
    return current_year - birth_year
    
#-- years_until() function. --#
def years_until(target_age, age):
    return(target_age - age)

#-- type_name() function. --#
def type_name(value):
    return type(value).__name__

#-- format_profile() function. --#
def format_profile(name, age, university, course):
    border = "+" + "-" * (CARD_WIDTH - 2) + "+"
    def make_row(label, value):
        content = f"{label:<10} : {value}"
        return "| " + f"{content:<{CARD_WIDTH - 4}}" + " |"
    return "\n".join([border, make_row("Name", name), make_row("Age", age), make_row("University", university), make_row("Course", course), border])

#-- main() function. --#
def main():
    #-- Enter BASIC iNFORMATION. --#
    name = str(input("Enter your name: "))
    birth_year = int(input("Enter your birth year: "))
    university = str(input("Enter your university: "))
    course = str(input("Enter your course: "))
    #-- Calculate age. --#
    age = calculate_age(birth_year, 2026)
    print(format_profile(name, age, university, course))
    print(make_greeting(name))
    print(years_until(30, age))


if __name__ == "__main__":
    main()