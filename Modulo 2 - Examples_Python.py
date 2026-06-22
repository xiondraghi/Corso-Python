#EX.1 Print Hello world on console
print("Hello, world!")

#---

#EX.2 Working with the print() function + experiments

#print("Hello, Python!")
#print("Nicole")


#Experiment: Removing the Quotes

#print("Hello, Python!")
#print(Nicole)


#Experiment: Removing the Parentheses

#print("Hello, Python!")
#print"Nicole"


#Experiment: Removing the Parentheses

#print("Hello, Python!")
#print('Nicole')


#Experiment: Multiple functions on the same line

#print("Hello, Python!") print("Nicole")


#---


#EX.3 Python's Strict Line Rule

#New Line Output and sequential execution
print("The itsy bitsy spider climbed up the waterspout.")
print("Down came the rain and washed the spider out.")

#Print empty line
print("The itsy bitsy spider climbed up the waterspout.")
print()
print("Down came the rain and washed the spider out.")


#---


#EX.4 The escape and newline characters

print("The itsy bitsy spider\nclimbed up the waterspout.")
print()
print("Down came the rain\nand washed the spider out.")


#---


#EX.5 Using multiple arguments
print("The itsy bitsy spider" , "climbed up" , "the waterspout.")


#---


#EX.6 Positional arguments
print("My name is", "Python.")
print("Monty Python.")


#---


#EX.7 Keywords arguments

#The "end" keyword argument
print("My name is ", end="")
print("Monty Python.")

#The "sep" keyword argument
print("My", "name", "is", "Monty", "Python.", sep="-")

#Mixing keyword arguments
print("My", "name", "is", sep="_", end="*")
print("Monty", "Python.", sep="*", end="*\n")

#Other examples:
print("Programming","Essentials","in", sep="***", end="...")
print("Python")

#---
#---

#Formatting the Output

#Original (don't edit)
print("    *")
print("   * *")
print("  *   *")
print(" *     *")
print("***   ***")
print("  *   *")
print("  *   *")
print("  *****")

#With fewer `print()` invocations (Using `\n`)**
print("    *\n   * *\n  *   *\n *     *\n***   ***")
print("  *   *\n  *   *\n  *****")

#Higher (Arrow scaled up)**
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

#Doubled (Using string multiplication)**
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