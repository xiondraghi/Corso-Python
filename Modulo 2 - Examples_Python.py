# ==============================================================================
# SECTION 2.1 - The "Hello, World!" Program
# ==============================================================================

# EX.1 Your very first program
print("Hello, world!")

# ---

# EX.2 LAB Working with the print() function
# print("Hello, Python!")
# print("Nicole")

# Experiment: Removing the Quotes
# print("Hello, Python!")
# print(Nicole)

# Experiment: Removing the Parentheses
# print("Hello, Python!")
# print"Nicole"

# Experiment: Removing the Parentheses (Single quotes)
# print("Hello, Python!")
# print('Nicole')

# Experiment: Multiple functions on the same line
# print("Hello, Python!") print("Nicole")

# ---

# EX.3 Instructions (Python's Strict Line Rule)
# New Line Output and sequential execution
print("The itsy bitsy spider climbed up the waterspout.")
print("Down came the rain and washed the spider out.")

# Print empty line
print("The itsy bitsy spider climbed up the waterspout.")
print()
print("Down came the rain and washed the spider out.")

# ---

# EX.4 Python escape and newline characters
print("The itsy bitsy spider\nclimbed up the waterspout.")
print()
print("Down came the rain\nand washed the spider out.")

# ---

# EX.5 Using multiple arguments
print("The itsy bitsy spider" , "climbed up" , "the waterspout.")

# ---

# EX.6 Positional arguments
print("My name is", "Python.")
print("Monty Python.")

# ---

# EX.7 Keyword arguments
# The "end" keyword argument
print("My name is ", end="")
print("Monty Python.")

# The "sep" keyword argument
print("My", "name", "is", "Monty", "Python.", sep="-")

# Mixing keyword arguments
print("My", "name", "is", sep="_", end="*")
print("Monty", "Python.", sep="*", end="*\n")

# LAB The print() function and its arguments (Other examples)
print("Programming","Essentials","in", sep="***", end="...")
print("Python")

# ---

# LAB Formatting the output
# Original (don't edit)
print("    *")
print("   * *")
print("  *   *")
print(" *     *")
print("***   ***")
print("  *   *")
print("  *   *")
print("  *****")

# With fewer print() invocations (Using \n)
print("    *\n   *  *\n  **    ***")
print("  *   *\n  *   *\n  *****")

# Higher (Arrow scaled up)
print("        *")
print("       * *")
print("      *   *")
print("     *     *")
print("    *       *")
print("   *         *")
print("  *           *")
print(" *             *")
print("******     ******")
print("     *     *")
print("     *     *")
print("     *     *")
print("     *     *")
print("     *     *")
print("     *     *")
print("     *******")

# Doubled (Using string multiplication)
print("        *        "*2)
print("       * *       "*2)
print("      *   *      "*2)
print("     *     *     "*2)
print("    *       *    "*2)
print("   *         *   "*2)
print("  *           *  "*2)
print(" *             * "*2)
print("******     ******"*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *******     "*2)


# ==============================================================================
# SECTION 2.2 – Python literals
# ==============================================================================

# EX.8 Literals – the data in itself (Strings vs Integers)
print("2")
print(2)

# ---

# EX.9 Integers (Underscores, Signs, Octal and Hexadecimal)
print(11_111_111)
print(-11_111_111)
print(+11111111)

# Octal Numbers (Base 8)
print(0o123)

# Hexadecimal Numbers (Base 16)
print(0x123)

# ---

# EX.10 Floats and Scientific Notation
print(0.4)
print(.4)
print(4.0)
print(4.)

# Scientific Notation (E notation)
print(3E8)
print(6.62607E-34)

# ---

# EX.11 Strings
# Using the Escape Character
print("I like \"Monty Python\"")
print('I\'m Monty Python.')

# Using Apostrophes/Single Quotes inside Double Quotes (and vice versa)
print('I like "Monty Python"')
print("I'm Monty Python.")

# ---

# EX.12 Boolean values
print(True > False)
print(True < False)

# ---

# EX.13 LAB Python literals - strings (Multi-line string with quotes)
print("\"I'm\"\n\"\"learning\"\"\n\"\"\"Python\"\"\"")


# ==============================================================================
# SECTION 2.3 – Operators - data manipulation tools
# ==============================================================================

# EX.14 Python as a calculator
print(2+2)

# ---

# EX.15 Basic operators
# Exponentiation
print(2 ** 3)
print(2 ** 3.)

# Multiplication
print(2 * 3) 
print(2. * 3)

# Standard Division (Always returns a float)
print(6 / 3)
print(6 / 3.)

# Integer / Floor Division (Rounds to the lesser integer)
print(6 // 4)  
print(-6 // 4)

# Remainder / Modulo
print(14 % 4)

# ---

# EX.16 Operators and their priorities / bindings
# Left-sided binding (Standard)
print(9 % 6 % 2) 

# Right-sided binding (Exponentiation exception)
print(2 ** 2 ** 3)

# Using Parentheses to override order
print((5 * ((25 % 13) + 100) / (2 * 13)) // 2)

# ==============================================================================
# SECTION 2.4 – Variables
# ==============================================================================

# EX.17 How to create and use a variable
var = 1
print(var)

# Printing multiple variables
account_balance = 1000.0
client_name = 'John Doe'
print(var, account_balance, client_name)

# Experiment: The "Undefined" Error (Case-sensitivity)
# var = 1
# print(Var) # This will cause a NameError!

# Combining Text and Variables
var = "3.8.5"
print("Python version: " + var)

# ---

# EX.18 How to assign a new value to an already existing variable (Increment & Overwrite)
# Incrementing Variables
var = 1
print(var)
var = var + 1
print(var)

# Overwriting Values
var = 100
var = 200 + 300
print(var)

# ---

# EX.19 Solving simple mathematical problems (Pythagorean theorem)
a = 3.0
b = 4.0
c = (a ** 2 + b ** 2) ** 0.5
print("c =", c)

# ---

# EX.20 LAB Variables (John, Mary, Adam apples)
# 1. Creating variables and assigning values
john = 3
mary = 5
adam = 6

# 2. Printing variables on one line separated by a comma
print(john, mary, adam, sep=',')

# 3. Creating a new variable for the total
total_apples = john + mary + adam

# 4. Printing the total
print(total_apples)

# 5. Experimenting with strings and integers
print("Total number of apples:", total_apples)

# Extra Experimentation
peter = 12.5
suzy = 2
print(peter / suzy)

# ---

# EX.21 Shortcut operators
x = 10
sheep = 0

x *= 2
sheep += 1

# ---

# EX.22 LAB Variables - a simple converter
kilometers = 12.25
miles = 7.38

# Math operations for conversion
miles_to_kilometers = miles * 1.61
kilometers_to_miles = kilometers / 1.61

# Outputting the results using the round() function
print(miles, "miles is", round(miles_to_kilometers, 2), "kilometers")
print(kilometers, "kilometers is", round(kilometers_to_miles, 2), "miles")

# ---

# EX.23 LAB Operators and expressions (Polynomial evaluation)
x = 0 # Hardcode your test data here (Try 0, 1, or -1)
x = float(x)

# Translating the algebraic expression into Python operators
y = 3 * x**3 - 2 * x**2 + 3 * x - 1

print("y =", y)


# ==============================================================================
# SECTION 2.5 - Comments
# ==============================================================================

# EX.24 Comments – why, when, and how?
# This program evaluates the hypotenuse c.
# a and b are the lengths of the legs.
a = 3.0
b = 4.0
c = (a ** 2 + b ** 2) ** 0.5  # We use ** instead of a square root.

# ---

# EX.25 LAB Comments (Refactoring bad code)
# This program computes the number of seconds in a given number of hours.
hours = 2 
seconds_in_hour = 3600 

print("Hours: ", hours)
print("Seconds in Hours: ", hours * seconds_in_hour) 

print("Goodbye")
# End of program.


# ==============================================================================
# SECTION 2.6 – Interaction with the user
# ==============================================================================

# EX.26 The input() function
print("Tell me anything...")
anything = input()
print("Hmm...", anything, "... Really?")

# EX.26b The input() function with an argument
anything = input("Tell me anything...")
print("Hmm...", anything, "...Really?")

# ---

# EX.27 The input() function – prohibited operations
# anything = input("Enter a number: ")
# something = anything ** 2.0  # This will cause a TypeError! input() returns strings.

# ---

# EX.28 Type casting (type conversions)
anything = float(input("Enter a number: "))
something = anything ** 2.0
print(anything, "to the power of 2 is", something)

# Removing Intermediate Variables (Optimized code)
# leg_a = float(input("Input first leg length: "))
# leg_b = float(input("Input second leg length: "))
# print("Hypotenuse length is", (leg_a**2 + leg_b**2) ** .5)

# ---

# EX.29 String operators (+ and *)
# The Concatenation Operator (+)
fnam = input("May I have your first name, please? ")
lnam = input("May I have your last name, please? ")
print("Your name is " + fnam + " " + lnam + ".")

# The Replication Operator (*)
print("James" * 3)
print(3 * "an")
print(5 * "2")

# Drawing shapes with strings
print("+" + 10 * "-" + "+")
print(("|" + " " * 10 + "|\n") * 5, end="")
print("+" + 10 * "-" + "+")

# ---

# EX.30 Type conversions once again (str() function)
leg_a = float(input("Input first leg length: "))
leg_b = float(input("Input second leg length: "))

# Using str() to concatenate a single string, instead of using commas
print("Hypotenuse length is " + str((leg_a**2 + leg_b**2) ** .5))

# ---

# EX.31 LAB Simple input and output (Simple calculator)
# Ask the user for input and immediately convert it to a float
a = float(input("Enter first value: "))
b = float(input("Enter second value: "))

# Perform the math directly inside the print() functions
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

print("\nThat's all, folks!")

# ---

# EX.32 LAB Operators and expressions (Nested Fraction)
x = float(input("Enter value for x: "))

# Careful nesting of parentheses is required here
y = 1.0 / (x + 1.0 / (x + 1.0 / (x + 1.0 / x)))

print("y =", y)

# ---

# EX.33 LAB Operators and expressions – 2 (Time Calculator)
hour = int(input("Starting time (hours): "))
mins = int(input("Starting time (minutes): "))
dura = int(input("Event duration (minutes): "))

# 1. Add the duration to the starting minutes
mins = mins + dura 

# 2. Extract the hidden hours from the total minutes and add them to the starting hour
hour = hour + mins // 60 

# 3. Correct the minutes to fall in the (0..59) range using modulo
mins = mins % 60 

# 4. Correct the hours to fall in the (0..23) range using modulo
hour = hour % 24 

# Print the result without spaces around the colon
print(hour, ":", mins, sep='')