# INDICE 📋

> Click the clipboard emoji you find beside the section titles to return here :D || Only works if using Obsidian!

## Section 1

- [[#2.1.1 Your very first program]]
- [[#2.1.2 The print() function]]
- [[#2.1.3 Function arguments]]
- [[#2.1.4 Function invocation]]
- [[#2.1.5 LAB Working with the print() function]]
- [[#2.1.6 The print() function and its effect, arguments, and values returned]]
- [[#2.1.7 Instructions]]
- [[#2.1.8 Python escape and newline characters]]
- [[#2.1.9 Using multiple arguments]]
- [[#2.1.10 Positional arguments]]
- [[#2.1.11 Keyword arguments]]
- [[#2.1.12 LAB The print() function and its arguments]]
- [[#2.1.13 LAB Formatting the output]]

---

## Section 2

- [[#2.2.1 Literals – the data in itself]]
- [[#2.2.2 Integers]]
- [[#2.2.3 Floats]]
- [[#2.2.4 Strings]]
- [[#2.2.5 Boolean values]]
- [[#2.2.6 LAB Python literals - strings]]

---

## Section 3

- [[#2.3.1 Python as a calculator]]
- [[#2.3.2 Basic operators]]
- [[#2.3.3 Operators and their priorities]]

---

## Section 4

- [[#2.4.1 Variables – data-shaped boxes]]
- [[#2.4.2 Variable names]]
- [[#2.4.3 How to create a variable]]
- [[#2.4.4 How to use a variable]]
- [[#2.4.5 How to assign a new value to an already existing variable]]
- [[#2.4.6 Solving simple mathematical problems]]
- [[#2.4.7 LAB Variables]]
- [[#2.4.8 Shortcut operators]]
- [[#2.4.9 LAB Variables - a simple converter]]
- [[#2.4.10 LAB Operators and expressions]]

---

## Section 5

- [[#2.5.1 Comments – why, when, and how?]]
- [[#2.5.2 Marking fragments of code]]
- [[#2.5.3 LAB Comments]]

---

## Section 6

- [[#2.6.1 The input() function]]
- [[#2.6.2 The input() function with an argument]]
- [[#2.6.3 The result of the input() function]]
- [[#2.6.4 The input() function – prohibited operations]]
- [[#2.6.5 Type casting (type conversions)]]
- [[#2.6.7 String operators]]
- [[#2.6.8 Type conversions once again the str() function]]
- [[#2.6.9 LAB Simple input and output]]
- [[#2.6.10 LAB Operators and expressions]]
- [[#2.6.11 LAB Operators and expressions – 2]]

---

## Other Links

- [[#Cheat Sheet]]
- [[#Modulo 2 Risultato test]]
# Modulo 2
---
## || SECTION 2.1 - The "Hello, World!" Program || [[#INDICE 📋|📋]]

### 2.1.1 Your very first program

**How to run your first code:** You can run the code directly in the editor window, and if everything goes okay, you will see the **line of text** appear in the console window. Alternatively, you can use **IDLE** to execute it:

- Launch Visual Studio Code and create a new Python source file ( .py ).
    
- Fill the file with your code.
    
- Name the file and save it.
    
- Run it to see the text.
    

**The Code:**

```python
print("Hello, world!")
```

**Anatomy of the Program:** This first program consists of the following parts, each playing a very important role in the code:

- the word `print`;
    
- an opening parenthesis `(`;
    
- a quotation mark `"`;
    
- a line of text: `Hello, World!`;
    
- another quotation mark `"`;
    
- a closing parenthesis `)`.

---
### 2.1.2 The print() function

Look at the line of code below:

```python
print("Hello, World!")
```

The word _print_ that you can see here is a **function name**. That doesn't mean that wherever the word appears it is always a function name. The meaning of the word comes from the context in which the word has been used.

Python functions, however, are more flexible, and can contain more content than their mathematical siblings.

A function (in this context) is a separate part of the computer code able to:

- **cause some effect** (e.g., send text to the terminal, create a file, draw an image, play a sound, etc.); this is something completely unheard of in the world of mathematics;
    
- **evaluate a value** (e.g., the square root of a value or the length of a given text) and **return it as the function's result**; this is what makes Python functions the relatives of mathematical concepts.
    

Moreover, many Python functions can do the above two things together.

**Where do functions come from?**

> [!info]- **From Python itself** 
> They may come **from Python itself**; the `print` function is one of this kind. Such a function is an added value received together with Python and its environment (it is **built-in**). You don't have to do anything special (e.g., ask anyone for anything) if you want to make use of it.

> [!info]- **From modules** 
> They may come from one or more of Python's add-ons named **modules**. Some of the modules come with Python, others may require separate installation - whatever the case, they all need to be explicitly connected with your code (we'll show you how to do that soon).

> [!info]- **From your code** 
> You can **write them yourself**, placing as many functions as you want and need inside your program to make it simpler, clearer and more elegant.

The name of the function should be **significant** (the name of the print function is self-evident). Of course, if you're going to make use of any already existing function, you have no influence on its name, but when you start writing your own functions, you should consider carefully your choice of names.

---
### 2.1.3 Function arguments

As we said before, a function may have an **effect** and a **result**. There's also a third, very important component: the **argument(s)**.

- **Mathematical functions** usually take one argument (e.g., $\sin(x)$ where $x$ is the measure of an angle).
    
- **Python functions** are more versatile. They can accept **any number of arguments** depending on what is needed to perform their tasks. This includes **zero** arguments!
    

**The Golden Rule of Parentheses `()`**

In spite of the number of arguments needed or provided, Python functions **strongly demand** the presence of a pair of parentheses (opening and closing).

- **With arguments:** You place them inside the parentheses. -> `print("Hello, World!")`
    
- **Without arguments:** You still must include the empty parentheses.
    

> [!tip]- Naming Convention
> 
> To distinguish ordinary words from function names in documentation or notes, always place a pair of empty parentheses after their names (e.g., the `print()` function), even if that function normally takes arguments.

#### String as the print() function's argument

Look at our previous example:

```python
print("Hello, World!")
```

The only argument delivered to the `print()` function here is a **string**.

- **The Role of Quotes (`"`):** The string is delimited with quotes. These quotes cut out a part of the code and assign a different meaning to it.
    
- **Data, not Code:** You can imagine the quotes telling Python: _"The text between us is not code. It isn't intended to be executed, and you should take it literally as it is."_
    

Almost anything you put inside the quotes will be taken literally as **data**.

> **Note:** So far, you have learned about two important parts of the code: the **function** and the **string** in terms of _syntax_. The next step is to discuss them in terms of _semantics_.

---

### 2.1.4 Function invocation

The **function name** (like `print`), along with the **parentheses** and its **argument(s)**, forms the **function invocation**.

```python
print("Hello, World!")
```

We will discuss this in more depth soon, but let's shed a little light on how it works right now.

**What happens when Python encounters an invocation?**

When Python reads a line of code like `function_name(argument)`, it follows a strict 5-step sequence:

1. **Name Check:** Python checks if the specified name is legal. It browses its internal data to find an existing function with that exact name. _If this search fails, Python aborts the code._
    
2. **Requirement Check:** Python verifies if you provided the correct number of arguments. For example, if a specific function demands exactly two arguments and the invocation delivers only one, it is considered an error and _the code's execution will be aborted_.
    
3. **Execution Jump:** Python temporarily leaves your code and "jumps" into the function you want to invoke. It takes your argument(s) along and passes them directly to the function.
    
4. **Function Execution:** The function executes its own internal code, causes the desired effect (if any), evaluates the desired result(s) (if any), and finishes its task.
    
5. **Return and Resume:** Finally, Python returns to your code—specifically to the place just after the invocation—and resumes its regular execution.

---

### 2.1.5 ==LAB==: Working with the print() function

The `print()` command, which is one of the easiest directives in Python, simply prints out a line to the screen.

In this lab scenario, we experiment with the syntax to see how Python reacts to variations and common mistakes.

#### 1. Standard Execution

Using the `print()` function with double quotes around the string is the standard way to execute this command.

```python
print("Hello, Python!")
print("Nicole")
```

#### 2. Experiment: Removing the Quotes

If you remove the double quotes around your name (e.g., `print(Nicole)`), Python will fail to run the code.

> [!error]- Resulting Error
> 
> `NameError: name 'Nicole' is not defined`
> 
> **Why?** Without the quotation marks, Python thinks `Nicole` is a variable name or another function, rather than a literal string of text to be printed.

#### 3. Experiment: Removing the Parentheses

If you remove the parentheses but put the double quotes back (e.g., `print"Nicole"`), the code will also fail.

> [!error]- Resulting Error
> 
> Python throws a **Syntax Error**.
> 
> **Why?** As learned previously, Python 3 _strictly_ demands the presence of opening and closing parentheses for function invocations.

#### 4. Further Experiments

You can play around with the code to test Python's flexibility:

- **Single Quotes:** Changing double quotes to single quotes (e.g., `print('Greg')`) works perfectly fine. Python accepts both for defining strings.
    
- **Multiple functions on the same line:** Placing multiple functions right next to each other on a single line like `print("Greg") print("Python")` will cause a syntax error. Python expects each standalone command to be on its own line.

![[Pasted image 20260622121711.png]]

---

### 2.1.6 The print() function and its effect, arguments, and values returned

When learning about any new function in Python, you should always ask three critical questions: What does it _do_ (effect), what does it _need_ (arguments), and what does it _give back_ (return value)?

#### 1. What effect does the `print()` function cause?

The primary job of the `print()` function is to output data. Specifically, it:

- Takes the arguments provided to it.
    
- Converts those arguments into a human-readable form (strings are naturally already readable).
    
- Sends this formatted data to the standard output device, which is usually your terminal or console screen.
    

> [!info]- **Full-Stack & Cloud Connection:**
> In cloud computing and backend development, `print()` (or its equivalent logging functions) is your lifeline. When your server is running remotely in the cloud, printing to the console (Standard Output or `stdout`) is how you track system health, monitor incoming API requests, and debug errors in real-time.

#### 2. What arguments does `print()` expect?

The `print()` function is incredibly flexible.

- It accepts **any** data type. You can pass strings, numbers, single characters, logical values (Booleans), or even complex data objects.
    
- It can take more than one argument, or even zero arguments (which just prints a blank line).
    

#### 3. What value does the `print()` function return?

This is a crucial programming concept: **`print()` returns `None`.**

- Its purpose is purely to cause an _effect_ (displaying text on a screen), not to evaluate a mathematical or logical expression and hand a usable result back to the program.
    
#### Key Takeaways

- **Effect:** Translates code data into human-readable text on the console.
    
- **Arguments:** Accepts an unlimited amount of arguments of any data type (strings, integers, objects, etc.).
    
- **Return Value:** Does not evaluate or return data; its return value is always `None`.
---
### 2.1.7 Instructions

A function invocation is one of many possible kinds of Python instruction. Any complex program usually contains many more instructions than one.

**Python's Strict Line Rule**

Python's syntax is quite specific regarding how multiple instructions are coupled in the code:

- Unlike most programming languages, Python requires that there **cannot be more than one instruction in a line**.
    
- A line can be empty (meaning it contains no instruction at all), but it must not contain two, three or more instructions. This is strictly prohibited.
    
- _Note:_ Python makes one exception to this rule – it allows a single instruction to spread across more than one line, which may be helpful when your code contains complex constructions.
    

**Expanding the Code**

Let's look at a program with multiple instructions:

```python
print("The itsy bitsy spider climbed up the waterspout.")
print("Down came the rain and washed the spider out.")
```

**Observations on Execution**

Running this code provides a good opportunity to make some observations:

- **New Line Output:** The program invokes the `print()` function twice, and you can see two separate lines in the console. This means that `print()` begins its output from a new line each time it starts its execution; you can change this behavior, but you can also use it to your advantage.
    
- **Sequential Execution:** Each `print()` invocation contains a different string as its argument, and the console content reflects it. This means that **the instructions in the code are executed in the same order** in which they have been placed in the source file. No subsequent instruction is executed until the previous one is completed (there are some exceptions to this rule, but you can ignore them for now).

Let's modify the previous example by adding an **empty** `print()` function invocation. It is called "empty" because we haven't delivered any arguments to the function.

```python
print("The itsy bitsy spider climbed up the waterspout.")
print()
print("Down came the rain and washed the spider out.")
```

**What happens when you run this code?**

If everything goes right, your console output will have a gap between the two strings.

As you can see, the empty `print()` invocation is not as empty as you may have expected.

- It actually outputs an **empty line**.
    
- Another correct interpretation is that it outputs a **newline**.
    

> [!info]-
>  Moving Forward Using an empty `print()` is just one way to produce a newline in the output console. There are other, more advanced ways to achieve this exact same effect, which will be introduced next.

---

### 2.1.8 Python escape and newline characters

#### The Escape Character (`\`)

The backslash (`\`) has a very special meaning when used inside strings – this is called the **escape character**.

- It acts as an announcement that the character immediately following it has a different, special meaning.
    
- The word "escape" means that the series of characters in the string briefly "escapes" its normal behavior to introduce something special.
    
#### The Newline Character (`\n`)

If you pair the escape character with the letter `n` (which stands for _newline_), you get `\n`.

- Together, they form a special symbol named a **newline character**.
    
- This symbol urges the console to start a new output line exactly where it is placed.
    
- **Important:** Even though you type two characters (`\` and `n`), Python translates this internally and sees it as **one** single character.
    

**Example Code:**

```python
print("The itsy bitsy spider\nclimbed up the waterspout.")
print()
print("Down came the rain\nand washed the spider out.")
```

_When executed, the text jumps to a new line exactly where the `\n` is located, acting just like hitting the "Enter" key inside your text._

#### Consequences of Escaping

Because the backslash triggers a special mode, it introduces a new rule for how we write text:

- If you actually want to print a literal backslash on the screen, you cannot just type one. You must "escape the escape character" by doubling it: `\\`.
    
- An invocation like `print("\")` will cause an error.
    
- An invocation like `print("\\")` is valid and will output a single `\`.
    
- Keep in mind that not all backslash-character pairs mean something special in Python; only specific combinations (like `\n`) act as functional escape sequences.
    

> [!info]- **Cloud & Full-Stack Bridge:** 
> Escape characters are everywhere in software architecture. If you are building a Python backend that generates JSON data for a web app, or if you are writing scripts that navigate Windows file directories (which use backslashes like `C:\Users\Admin`), mastering how to properly escape characters using `\\` is critical to prevent your application from crashing due to malformed string paths!

#### Key Takeaways

- `\` is the **escape character**; it changes the meaning of the character right next to it.
    
- `\n` creates a **newline** in your console output.
    
- Python reads `\n` as one single character, not two.
    
- To print a literal backslash, you must double it: `\\`.
---

### 2.1.9 Using multiple arguments

So far, we have tested the `print()` function's behavior with zero arguments and with one argument. Now, let's feed the function with more than one argument.

Look at the following code:

```python
print("The itsy bitsy spider" , "climbed up" , "the waterspout.")
```

**Understanding the Syntax**

- **Three Arguments:** This is a single `print()` function invocation, but it contains **three** separate arguments, which are all strings.
    
- **The Comma Separator:** Arguments are always separated by commas. (Note: the spaces around the commas in the example code above are just to make them more visible; they are not required by Python).
    
- **Syntax vs. Text:** Commas separating the arguments are a strict part of Python's syntax. In contrast, a comma placed _inside_ a string's quotation marks is just literal text intended to be shown in the console.
    

**The Output Behavior**

If you look closely at the code, there are no spaces at the ends or beginnings of the words inside the strings. However, the console outputs this:

`The itsy bitsy spider climbed up the waterspout.`

The spaces miraculously appeared in the final sentence! This demonstrates two very important conclusions about the `print()` function:

1. A `print()` function invoked with more than one argument outputs them all on **one single line**.
    
2. The `print()` function puts a **space between the outputted arguments** entirely on its own initiative.

---

### 2.1.10 Positional arguments

Now that you know a bit about the `print()` function customs, it's time to see how to change them.

Look at the following code example:

```python
print("My name is", "Python.")
print("Monty Python.")
```

**The Positional Way**

The way in which we are passing the arguments into the `print()` function in the example above is the most common in Python, and it is called the **positional way**.

- This name comes from the fact that the meaning of the argument is dictated entirely by its position.
    
- For example, the second argument will always be outputted after the first, not the other way around.

---

### 2.1.11 Keyword arguments

Python offers another mechanism for the passing of arguments, which can be helpful when you want to convince the `print()` function to change its default behavior.

This mechanism is called **keyword arguments**. The name stems from the fact that the meaning of these arguments is taken from the special word (keyword) used to identify them, not from their location (position).

**Rules for using Keyword Arguments:**

1. A keyword argument consists of three elements: a **keyword** identifying the argument, an **equal sign** (`=`), and a **value** assigned to that argument.
    
2. **Crucial Rule:** Any keyword arguments have to be put **after the last positional argument**.
    

#### 1. The `end` keyword argument

The `end` keyword argument determines the characters the `print()` function sends to the output _once it reaches the end_ of its positional arguments.

- **Default Behavior:** By default, the `print()` function acts as if the `end` keyword argument is implicitly used like this: `end="\n"`. This is why every normal `print()` ends with a new line.
    
- **Customizing `end`:** You can set it to a space `end=" "`, a specific character, or even an empty string `end=""` (which outputs absolutely nothing at the end, not even a newline).
    

**Example:**

```python
print("My name is ", end="")
print("Monty Python.")
```

> ***Output***: My name is Monty Python.


> [!info]- Note:
> **no newlines have been sent to the output**.

#### 2. The `sep` keyword argument

We know that the `print()` function separates its outputted arguments with spaces by default. The `sep` (separator) keyword argument changes this behavior.

- Like `end`, the string assigned to `sep` can be of any length or even an empty string.
    

**Example:**

```python
print("My", "name", "is", "Monty", "Python.", sep="-")
```

> ***Output***: My-name-is-Monty-Python.

> [!info]- Note:
> the sep argument's value may be an empty string, too

#### 3. Mixing Keyword Arguments

Both keyword arguments may be **mixed in one invocation**.

**Example of interaction:**

```python
print("My", "name", "is", sep="_", end="*")
print("Monty", "Python.", sep="*", end="*\n")
```

> ***Output***: My_name_is* Monty* Python.*

---

### 2.1.12 ==LAB==: The print() function and its arguments

In this lab, we put the `sep` and `end` keyword arguments into practice to format a specific string of text.

**Scenario**

The goal is to modify the first line of code using the `sep` and `end` keywords to match the expected output. A strict rule for this exercise is to **not change anything** in the second `print()` invocation.

**Expected Output:**

*`Programming***Essentials***in...Python`*

**Initial Code:**

```python
print("Programming","Essentials","in")
print("Python")
```

**Final Working Code:**

```python
print("Programming","Essentials","in", sep="***", end="...")
print("Python")
```

> [!success] How it works
> 
> The first function prints 
> `Programming***Essentials***in...` 
> and leaves the cursor exactly at the end of the dots. The second function immediately catches that cursor and prints `Python`, completing the sentence on a single line!

---
### 2.1.13 ==LAB==: Formatting the output

**Scenario**

This lab strongly encourages playing with the code and making (even destructive) amendments to learn how Python reacts to different formatting techniques and intentional errors.

The main goals of the exercise are to experiment with the following:

- **Minimizing** the number of `print()` function invocations by inserting the `\n` sequence directly into the strings.
    
- **Scaling** the arrow to make it twice as large while keeping the proportions.
    
- **Duplicating** the arrow side-by-side using the string multiplication trick: `"string" * 2`.
    
- **Causing intentional errors** (like removing quotes, removing parentheses, or changing `print` to `Print` with a capital 'P') to see exactly how and where Python reports the error.
    
- **Testing quotes** by replacing double quotes with single quotes to verify they work identically.
    

#### Sample Solutions

Here are the various iterations of the code demonstrating the different formatting techniques requested in the lab:

**1. Original Version**

```python
print("    *")
print("   * *")
print("  *   *")
print(" *     *")
print("***   ***")
print("  *   *")
print("  *   *")
print("  *****")
```

**2. With fewer `print()` invocations (Using `\n`)**

By using the newline character, we can compress multiple lines of output into a single `print()` function.

```python
print("    *\n   * *\n  *   *\n *     *\n***   ***")
print("  *   *\n  *   *\n  *****")
```

**3. Higher (Arrow scaled up)**

Manually adding spaces and asterisks to maintain the proportions of a larger arrow.

```python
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
```

**4. Doubled (Using string multiplication)**

A very useful trick: multiplying a string by an integer repeats that string seamlessly. Notice how extra spaces are added at the end of each string so the two arrows don't collide!

```python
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
```

---
---

## || SECTION 2.2 – Python literals || [[#INDICE 📋|📋]]

### 2.2.1 Literals – the data in itself

Now that you have a little knowledge of the `print()` function, it's time to learn about a very important new programming term: the **literal**.

> [!info] Definition
> 
> A **literal** is data whose values are determined by the literal itself. You use literals to encode data and put them directly into your code.

**Understanding the Concept:**

To understand this, let's compare two different sets of characters:

- `123` **is a literal**. When you look at it, you immediately know it represents the value _one hundred twenty-three_. The data defines itself.
    
- `c` **is NOT a literal**. It could represent the speed of light, a constant in math, or a variable in your code. You cannot know its value without additional context or knowledge.
    

#### Two Different Types of Literals

Let's look at a simple experiment using the `print()` function:

```python
print("2")
print(2)
```

If you run this code, the console will output two identical lines showing `2`. However, you are actually looking at two completely different types of literals:

1. **A string (`"2"`):** You already know this one. Internally, in the computer's memory, this exists just as a string—a series of letters or text characters.
    
2. **An integer number (`2`):** This is completely new. Internally, this number is converted into a machine representation (a set of bits) designed for mathematical calculations.
    

**The Magic of `print()`:**

Even though strings and integers are stored in completely different ways inside the computer's memory, the `print()` function is able to handle both and show them in a form that is readable to humans on the console.

---

### 2.2.2 Integers

Modern computers handle numbers in two primary types:

1. **Integers:** Whole numbers (no fractional part).
    
2. **Floats:** Floating-point numbers (contain a fractional part).
    

The way you type a literal in your code determines its **type** in the computer's memory.

#### Rules for typing Integers

When writing integer literals in Python, you must follow strict formatting rules:

- **Continuous digits:** An integer is just a string of digits.
    
- **Prohibited:** You cannot use commas or spaces to format large numbers. `11,111,111` or `11 111 111` will cause an error.
    
- **Allowed (The Underscore):** Python allows underscores `_` to make large numbers readable. `11_111_111` is perfectly valid.
    
- **Signs:** Use a minus `-` for negative numbers (`-111`). A plus `+` for positive numbers is allowed but completely optional (`+111` is the same as `111`).
    

#### Octal and Hexadecimal Numbers

Python allows you to write integers using two additional mathematical systems. The `print()` function will always automatically convert these back to standard decimal numbers when showing them on the console.

> [!info] Octal Numbers (Base 8)
> 
> - **Prefix:** Must start with `0o` or `0O` (zero followed by the letter O).
>     
> - **Rule:** Can only contain digits from `0` to `7`.
>     
> - **Example:** `print(0o123)` outputs the decimal value `83`.
>     

> [!info] Hexadecimal Numbers (Base 16)
> 
> - **Prefix:** Must start with `0x` or `0X` (zero followed by the letter X).
>     
> - **Example:** `print(0x123)` outputs the decimal value `291`.
>

#### Examples of Codes and their outputs

**1. Integers (Underscores and Signs)**

```python
print(11_111_111)
print(-11_111_111)
print(+11111111)
```

> _Output:_

```
11111111
-11111111
11111111
```

**2. Octal Numbers (Base 8)**

```python
print(0o123)
```

> _Output:_ `83`

**3. Hexadecimal Numbers (Base 16)**

```python
print(0x123)
```

> _Output:_ `291`

---

### 2.2.3 Floats

Floating-point numbers (or simply **floats**) are numbers that contain a decimal fraction.

**Core Rules:**

- **Use a point, never a comma:** You must use `.` for decimals. Using `,` will cause errors.
    
- **The point defines the type:** `4` is an integer. `4.0` is a float. Python stores them in memory in completely different ways.
    

**Shortcuts:**

You can omit the zero if it is the only digit before or after the decimal point.

```python
# These are identical in value and type
print(0.4)
print(.4)

print(4.0)
print(4.)
```

#### Scientific Notation (E notation)

When dealing with extremely large or extremely small numbers, Python uses scientific notation using the letter `E` or `e` (which stands for _exponent_).

- **Meaning:** `E` reads as _"times ten to the power of"_.
    
- **Syntax Rule:** The value _after_ the `E` (the exponent) **must** be an integer. The value _before_ the `E` (the base) can be an integer or a float.
    

**Large Numbers Example:**

$3 \times 10^8$ (Speed of light)

```python
print(3E8)
```

**Small Numbers Example:**

$6.62607 \times 10^{-34}$

```python
print(6.62607E-34)
```

> [!warning] Automatic Conversion
> 
> Python will always choose the shortest, most economical way to display a number. If you type a massive float with many zeros, Python will automatically output it in `E` notation.
> 
> **Input:** `print(0.0000000000000000000001)`
> 
> **Output:** `1e-22`

---

### 2.2.4 Strings

Strings are used when you need to process text, not numbers.

- **The Core Rule:** Strings must always be delimited by quotes.
    
- Example: `"I am a string."`
    

#### The Catch: Quotes inside Quotes

How do you print a message that already contains quotes, like: `I like "Monty Python"`?

If you just put quotes around it (`print("I like "Monty Python"")`), Python will get confused and throw an error.

There are two solutions to this problem:

**Solution 1: The Escape Character (`\`)**

You can use the backslash to "escape" the inner quotes. This tells Python that the next character is just a normal text character, not the end of the string.


```python
print("I like \"Monty Python\"")
```

**Solution 2: Using Apostrophes (Single Quotes)**

Python treats double quotes (`"`) and single quotes/apostrophes (`'`) exactly the same. You can use one to enclose the other.

If your text contains double quotes, wrap the whole string in single quotes:

```python
print('I like "Monty Python"')
```

#### Coding Strings: Apostrophes inside Apostrophes

The exact same rules apply if you need to print an apostrophe (like in `I'm Monty Python.`).

You can escape the apostrophe:

```python
print('I\'m Monty Python.')
```

Or you can wrap the string in double quotes:

```python
print("I'm Monty Python.")
```

> [!info]- Empty Strings
> The backslash is powerful, but remember one more fundamental rule: **a string can be empty**. It may contain no characters at all, but it remains a valid string type in Python.
> Example: `""` or `''`

---

### 2.2.5 Boolean values

Boolean literals are used to represent a very specific and abstract concept: **truthfulness**.

Computers only understand two kinds of answers: "Yes, this is true" or "No, this is false".

**The Two Values:**

- `True` (internally treated as `1`)
    
- `False` (internally treated as `0`)
    

**Strict Rule: Case-Sensitivity**

You must write these values exactly as they are, with the first letter capitalized.

Typing `true`, `TRUE`, or `false` will cause an error in Python.

#### Challenge: Comparing Booleans

What happens if you try to compare these two values using greater than (`>`) or less than (`<`) operators?

```python
print(True > False)
print(True < False)
```

**Console Output:**

```
True
False
```

> **Explanation:** Because Python secretly evaluates `True` as `1` and `False` as `0`, the first statement is asking if `1 > 0` (which is True), and the second is asking if `1 < 0` (which is False).

---

### 2.2.6 LAB: Python literals - strings

**Scenario**

The goal is to write a one-line piece of code using the `print()` function to match a specific three-line output. This requires perfectly combining newline characters and escape characters within a single string.

**Expected Output:**

```python
"I'm"
""learning""
"""Python"""
```

> _Note: The output requires printing literal double quotes around each word, increasing in number per line, plus an apostrophe inside the first word)._

#### Solution & Breakdown

To achieve this in a single line, you must use `\n` to break the text into three lines, and `\"` to print the literal double quotes without accidentally closing the main string.

**Working Code:**

```python
print("\"I'm\"\n\"\"learning\"\"\n\"\"\"Python\"\"\"")
```

**Why it works:**

- `\"` prints a literal `"`.
    
- `I'm` prints normally (the apostrophe doesn't need escaping because the main string is wrapped in double quotes).
    
- `\n` jumps to the next line.
    
- `\"\"` prints two literal `""`.
    
- `\n` jumps to the third line.
    
- `\"\"\"` prints three literal `"""`.

---
## || SECTION 2.3 – Operators - data manipulation tools || [[#INDICE 📋|📋]]

### 2.3.1 Python as a calculator

We have already seen that the `print()` function is able to show the values of the literals passed to it as arguments. However, it actually has another completely new side.

Take a look at the following snippet:

```python
print(2+2)
```

**The Output:**

If you run this code, the console will not output the text "2+2". Instead, you will see the number `4`.

**Key Takeaway:**

- Instead of simply displaying the literal characters, Python evaluates the mathematical expression inside the parentheses first.
    
- Without taking this too seriously, you've just discovered that Python can be used as a calculator.
    
- While it may not be a very handy or pocket-sized one, it is a calculator nonetheless, and you are free to experiment with other operators.

---

### 2.3.2 Basic operators

An **operator** is a symbol that operates on values (e.g., `+`, `-`, `*`, `/`).

Data and operators connected together form **expressions**. The simplest expression is a literal itself.

**The General Type Rule:**

For most operators:

- If **both** arguments are integers, the result is an integer.
    
- If **at least one** argument is a float, the result is a float.
    
#### 1. Exponentiation ()

Calculates the power of a number. Follows the general type rule.

```python
print(2 ** 3)  # 
print(2 ** 3.) # 
```

> _Output:_ 

```
8
8.0
```

#### 2. Multiplication (`*`)

Standard multiplication. Follows the general type rule.

```python
print(2 * 3) 
print(2. * 3) 
```

> _Output:_

```
6
6.0
```
#### 3. Standard Division (`/`)

**Exception to the rule:** The result of a standard division is **always a float**, even if it looks like an integer.

```python
print(6 / 3)
print(6 / 3.)
```

> _Output:_ 
 
```
2.0
2.0
```
#### 4. Integer / Floor Division (`//`)

Differs from standard division in two ways:

1. The result lacks the fractional part (it is rounded).
    
2. It conforms to the general integer vs. float rule (unlike standard `/`).
    

**The Rounding Rule (Crucial):**

Rounding always goes to the **lesser integer** (floor division). This is especially important for negative numbers.

```python
print(6 // 4)  
print(-6 // 4)
```

> _Output:_ 

```
1
-2 (because -1.5 rounds down to -2)
```
#### 5. Remainder / Modulo (`%`)

Returns the value left over after dividing one value by another to produce an integer quotient.

```python
print(14 % 4)
```

> _Output:_ `2`

#### 6. Addition (`+`) and Subtraction (`-`)

Standard mathematical operations. Follow the general type rule.

**Unary vs. Binary Operators**

- **Binary:** Expects two arguments (e.g., `4 - 2` or `-4 + 4`).
    
- **Unary:** Expects only one argument. Used to set or change the sign of a number (e.g., `-1.1` or `+2`).
    

> **Warning:** Division by zero does not work for `/`, `//`, or `%`. It will crash your program.

---

### 2.3.3 Operators and their priorities

When an expression contains more than one operator, Python must decide which operation to perform first. It does this using two main concepts: **Priorities** and **Bindings**.

#### 1. The Hierarchy of Priorities

Python defines strict priorities for all operators. Operators with a higher priority perform their operations _before_ operators with a lower priority (e.g., multiplication precedes addition).

**Python's Priority Table (Highest to Lowest):**

|**Priority**|**Operator**|**Type**|**Note**|
|---|---|---|---|
|**1**|`**`|Exponentiation|Evaluated first|
|**2**|`+`, `-`|Unary|Setting the sign of a number (e.g., `-2`)|
|**3**|`*`, `/`, `//`, `%`|Binary|Multiplication, Divisions, Modulo|
|**4**|`+`, `-`|Binary|Addition, Subtraction|

#### 2. Operators and their Bindings

If an expression contains operators with the **exact same priority** (e.g., `*` and `%`), Python uses **binding** to determine the direction of computation.

- **Left-sided binding (The Standard):** Most Python operators evaluate from **left to right**.
    
    ```python
    print(9 % 6 % 2) 
    # Step 1: 9 % 6 = 3
    # Step 2: 3 % 2 = 1
    ```

> _Output:_`1`

- **Right-sided binding (The Exception):** The exponentiation operator () is the exception. It evaluates from **right to left**.
    
    
    ```python
    print(2 ** 2 ** 3)
    # Step 1: 2 ** 3 = 8  <-- Evaluates the right side first!
    # Step 2: 2 ** 8 = 256
    ```

> _Output:_ `256`

#### 3. Operators and Parentheses `()`

You are always allowed to use **parentheses**, which completely override the natural order of calculation.

- **The Absolute Rule:** Subexpressions in parentheses are **always** calculated first.
    
- **Best Practice:** You can (and should) use parentheses to improve the readability of a complex expression, even if they don't strictly change the mathematical order of operations.
    

```python
print((5 * ((25 % 13) + 100) / (2 * 13)) // 2)
```

> _Output:_ `10.0`

---
## || SECTION 4 – Variables || [[#INDICE 📋|📋]]

### 2.4.1 Variables – data-shaped boxes

It is fairly obvious that Python allows you to encode literals and perform operations with them. But how do you **store the results** of these operations so you can use them again later?

Python offers special "boxes" (or "containers") for this exact purpose. These boxes are called **variables**.

- The name itself suggests that the content of these containers can be varied (changed) over time.
    

**What makes up a variable?** Every Python variable consists of two essential components:

1. A **name**
    
2. A **value** (the actual content stored inside the container)
    

**The Developer's Role:** Variables do not appear in a program automatically. As a developer, you must explicitly decide:

- How many variables you need.
    
- Which variables to use for specific tasks.
    
- What names to give them.
    

---

### 2.4.2 Variable names

If you want to give a name to a variable (or a function), you must follow some strict rules:

* **Allowed Characters:** Must be composed only of upper-case letters, lower-case letters, digits, and the underscore character (`_`). 

> [!info]- Note:
> Python 3 allows non-Latin characters as well).

* **Starting Character:** Must begin with a letter or an underscore (an underscore is technically treated as a letter). It *cannot* begin with a digit.

* **Case-Sensitivity:** Upper and lower-case letters are treated as completely different characters (`Alice` and `ALICE` are two different variables).

* **No Reserved Words:** The name must not be any of Python's reserved keywords.

**Examples:**
* **Correct:** `MyVariable`, `i`, `t34`, `Exchange_Rate`, `_`, `days_to_christmas`
* **Incorrect:** `10t` (starts with a digit), `!important` (contains invalid character `!`), `exchange rate` (contains a space).

> [!tip]- PEP 8: Python's Style Guide
> The official style guide recommends that variable and function names should be **lowercase, with words separated by underscores** to improve readability (e.g., `my_variable`, `exchange_rate`).

---

#### Keywords (Reserved Words)

Python has a specific list of 33 reserved keywords. These words play a very special role in every Python program, and their meaning is predefined. To make them easier to remember, here they are grouped by their category:

**Values & Logic**
* `True`, `False`, `None` (The core value keywords)
* `and`, `or`, `not` (Logical operators)
* `is`, `in` (Identity and membership testing)

**Control Flow & Loops**
* `if`, `elif`, `else` (Conditional statements)
* `for`, `while` (Loops)
* `break`, `continue`, `pass` (Loop control and placeholders)

**Functions & Classes**
* `def`, `return`, `yield`, `lambda` (Building and returning from functions)
* `class` (Building objects)

**Exceptions (Error Handling)**
* `try`, `except`, `finally`, `raise`, `assert` (Catching and managing errors)

**Imports & Variables**
* `import`, `from`, `as` (Loading external modules)
* `global`, `nonlocal`, `del` (Managing variable scopes and deletion)
* `with` (Context managers, usually for opening files)

**Important Naming Rules:**
* **The Golden Rule:** You must *never* use these words as names for your variables, functions, or any other named entities. It is strictly prohibited.
* **The Case-Sensitive Loophole:** Because Python is case-sensitive, you can technically modify any of these words by changing the case of a letter. For example, `import` is prohibited, but `Import` (with a capital I) is allowed. *(Though usually, it's better to just pick a more descriptive, non-confusing name!)*

---

### 2.4.3 How to create a variable

What can you put inside a variable? **Anything.**
You can use a variable to store any value (integers, floats, strings, or other types). Because they are *variable*, the content can change as often as you need: a variable can hold an integer one moment, and be updated to hold a string the next.

#### The Creation Rule (Assignment)

In Python, a variable comes into existence **as a result of assigning a value to it**.
Unlike many other programming languages, you do not need to declare a variable in any special way before using it. If you assign a value to a nonexistent variable, the variable is **automatically created**.

**The Syntax:**
1. Write the name of the desired variable.
2. Use the equal sign (`=`), which acts as the **assignment operator**.
3. Write the value you want to put into the variable.

**Example:**
```python
var = 1
print(var)
```
---

### 2.4.4 How to use a variable

You are allowed to use as many variable declarations as you need to achieve your goal. You can easily pass these variables into functions, just like you would with normal literals.

```python
var = 1
account_balance = 1000.0
client_name = 'John Doe'

# You can print multiple variables at once
print(var, account_balance, client_name)
````

> _Output:_ `1 1000.0 John Doe`

#### The "Undefined" Error

You are **not allowed** to use a variable that doesn't exist (a variable that has not been assigned a value yet). Trying to do so will crash your program.

Python

```python
var = 1
print(Var)
```

> _Output:_ `NameError: name 'Var' is not defined`

**Why did this fail?** Remember that Python is case-sensitive! We created a variable named `var` (lowercase), but asked Python to print `Var` (capital V). Because `Var` has never been assigned a value, Python has no idea what it is.

#### Combining Text and Variables

You can use the `print()` function to combine literal text and variables together.

If both the literal text and the variable are strings, you can glue them together using the `+` operator.

Python

```python
var = "3.8.5"
print("Python version: " + var)
```

> _Output:_ `Python version: 3.8.5`

---

### 2.4.5 How to assign a new value to an already existing variable

How do you assign a new value to a variable that already exists? In exactly the same way you created it. You just use the equal sign (`=`).

The equal sign is the **assignment operator**. 
* It assigns the value of its right argument to the variable on the left.
* The right side can be a simple literal, or an arbitrarily complex expression involving other variables and math operators.

#### The "Contradiction" (Incrementing Variables)

Look at this common programming pattern:
```python
var = 1
print(var)
var = var + 1
print(var)
````

> _Output:_ 

```
1
2
```

A mathematician would protest looking at line 3 (`var = var + 1`), because no value can be equal to itself plus one. However, you must remember that **in Python, `=` does NOT mean "is equal to"**. It means "assign a value".

**How to read it:**

"Take the _current_ value of the variable `var` (which is 1), add 1 to it, and store that new result back into the variable `var`".

In effect, the value of the variable has been **incremented** by one.

#### Overwriting Values

If you assign a completely new expression to an existing variable, the old value is permanently erased and replaced.

```Python
var = 100
var = 200 + 300
print(var)
```

_Output:_ `500`

_(The initial value of 100 is completely destroyed when the new value of 500 is assigned to the box)._

---

### 2.4.6 Solving simple mathematical problems

Now that you know how to assign values to variables and use operators, you can construct short programs to solve mathematical problems.

Let's look at the Pythagorean theorem: _The square of the hypotenuse is equal to the sum of the squares of the other two sides_.

To evaluate the length of the hypotenuse (side $c$), given sides $a$ and $b$, we use this mathematical formula:

$c = \sqrt{a^2 + b^2}$

#### How to write it in Python

Python doesn't have a built-in "square root" symbol on the keyboard, but we can use the exponentiation operator () to achieve the same result.

- Remember from math class: $\sqrt{x} = x^{(1/2)}$ (or $x^{0.5}$).
    
Here is the code to solve the theorem:

```Python
a = 3.0
b = 4.0
c = (a ** 2 + b ** 2) ** 0.5
print("c =", c)
```

**Output:**

`c = 5.0`

**Breakdown of line 3:**

1. `a 2` calculates the square of $a$.
    
2. `b 2` calculates the square of $b$.
    
3. The parentheses ensure these two squares are added together first.
    
4. Finally, `0.5` calculates the square root of that sum, giving us the final length of the hypotenuse $c$.

---

### 2.4.7 LAB: Variables

**Scenario**

Here is a short story: _Once upon a time in Appleland, John had three apples, Mary had five apples, and Adam had six apples. They were all very happy and lived for a long time. End of story._

The goal of this lab is to translate this story into Python code by creating variables, performing basic arithmetic, and formatting the output.

**Task Requirements:**

- Create the variables `john`, `mary`, and `adam` and assign them their respective values.
    
- Print the variables on one line, separated by a comma.
    
- Create a new variable named `total_apples` equal to the addition of the three previous variables and print it.
    
- Experiment by combining strings and integers in the `print()` function.
    
#### Solution & Code Breakdown

Here is the code that successfully completes all the tasks in the scenario:

```Python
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

# --- Extra Experimentation ---
peter = 12.5
suzy = 2
print(peter / suzy)
```

**Key Takeaways from the code:**

- You can easily pass multiple variables into a single `print()` function.
    
- Using the keyword argument `sep=','` changes the default space separator into a comma.
    
- A variable (`total_apples`) can be created by assigning it the result of a mathematical expression containing other variables (`john + mary + adam`).

---

### 2.4.8 Shortcut operators

Very often in programming, we want to use the exact same variable on both the right and left sides of the `=` operator.

For example, updating a counter or a power:

```python
x = x * 2
sheep = sheep + 1
```

To make a developer's life easier, Python offers a shortened way of writing operations like these using **shortcut operators**.

You can rewrite the code above as follows:

```python
x *= 2
sheep += 1
```

#### The General Rule

If `op` represents a two-argument mathematical operator (like `+`, `-`, `*`, `/`, `%`, ``), and it is used in this context:

`variable = variable op expression`

...then it can always be simplified to:

`variable op= expression`

#### Common Examples

Here is how common expressions translate into their shortcut forms:

* **Addition:** `i = i + 2 * j` becomes `i += 2 * j`
* **Division:** `var = var / 2` becomes `var /= 2`
* **Modulo:** `rem = rem % 10` becomes `rem %= 10`
* **Subtraction:** `j = j - (i + var + rem)` becomes `j -= (i + var + rem)`
* **Exponentiation:** `x = x  2` becomes `x = 2`

---

### 2.4.9 LAB: Variables - a simple converter

**Scenario**

The goal of this lab is to build a simple distance converter that changes miles to kilometers, and kilometers to miles.

- **Conversion Rate:** `1 mile` is equal to approximately `1.61 kilometers`.
    

#### Introducing the `round()` function

This lab introduces a new built-in function called `round()`. Its job is to round an outputted result to a specific number of decimal places.

- **Syntax:** `round(variable_name, number_of_decimal_places)`
    
- **Example:** `round(miles_to_kilometers, 2)` will round the result to exactly two decimal places.
    

#### Solution & Code Breakdown

Here is the completed code that correctly converts the values and prints the expected output:

```Python
kilometers = 12.25
miles = 7.38

# Math operations for conversion
miles_to_kilometers = miles * 1.61
kilometers_to_miles = kilometers / 1.61

# Outputting the results using the round() function
print(miles, "miles is", round(miles_to_kilometers, 2), "kilometers")
print(kilometers, "kilometers is", round(kilometers_to_miles, 2), "miles")
```

**Key Takeaways:**

1. **Math Logic:** To convert miles to kilometers, you **multiply** by `1.61`. To convert kilometers back to miles, you **divide** by `1.61`.
    
2. **Combining outputs:** The `print()` function seamlessly combines raw variables (`miles`), literal strings (`"miles is"`), and other functions (`round()`) all in one line, separated by commas.
    

---

### 2.4.10 LAB: Operators and expressions

**Scenario**

The goal of this lab is to translate a classical algebraic expression into valid Python code.

- **The Formula:** $y = 3x^3 - 2x^2 + 3x - 1$
    
#### The "Hidden" Multiplication Operator

In classical math, it's common to omit the multiplication sign (e.g., writing $3x$ instead of $3 \cdot x$).

**In Python, this is strictly prohibited.** You must _always_ write the multiplication operator explicitly using the asterisk (`*`).

#### Solution & Code Breakdown

Here is how you translate the formula into Python, testing it with the first sample input ($x = 0$):

```Python
x = 0 # Hardcode your test data here
x = float(x)

# Translating the algebraic expression into Python operators
y = 3 * x**3 - 2 * x**2 + 3 * x - 1

print("y =", y)
```

**Testing the other scenarios:**

If you change line 1 to hardcode the other test values, the formula will correctly evaluate them:

- If `x = 1`, output is `y = 3.0`
    
- If `x = -1`, output is `y = -9.0`
    

---
## || SECTION 2.5 - Comments || [[#INDICE 📋|📋]]

### 2.5.1 Comments – why, when, and how?

A **comment** is a remark inserted into a program that is addressed to humans (other developers or your future self), not to the computer.

- It is used to explain how the code works, the meaning of variables, or to leave author information.
    
- Comments are completely **omitted at runtime** – Python ignores them entirely, treating them as a single space.
    
#### How to write comments

In Python, a comment begins with a **`#` (hash)** sign and extends to the end of the line.

If you want a comment to span multiple lines, you must put a hash in front of every single line.

```Python
# This program evaluates the hypotenuse c.
# a and b are the lengths of the legs.
a = 3.0
b = 4.0
c = (a ** 2 + b ** 2) ** 0.5  # We use ** instead of a square root.
```

#### Best Practice: "Self-commenting" code

Good, responsible developers describe important pieces of code. However, the absolute best way to comment variables is to name them in an unambiguous manner.

For example, if a variable stores the area of a square, naming it `square_area` is obviously better than naming it `aunt_jane`. When a variable name clearly describes its purpose without needing extra explanation, we say the name is **self-commenting**.

---

### 2.5.2 Marking fragments of code

Comments are also incredibly useful for **marking a piece of code that currently isn't needed**.

By placing a `#` in front of a working line of code, you force Python to ignore it. This is often called "commenting out" the code.

**Why do this?**

This technique is frequently used during the testing of a program to isolate the exact place where an error might be hidden, without having to permanently delete your code. If you want the code to run again, you simply "uncomment" it by removing the hash.

> [!tip] Keyboard Shortcut
> 
> If you want to quickly comment or uncomment multiple lines of code at once, select the lines in your editor and use the following shortcut:
> 
> - **Windows:** `CTRL + /`
>     
> - **Mac OS:** `CMD + /`
>

---

Ecco gli appunti per questo laboratorio, scritti direttamente in testo formattato pronti per essere incollati su Obsidian.

---

### 2.5.3 LAB: Comments

**Scenario**
The goal of this lab is to take a poorly commented piece of code and improve it. This involves adding, removing, or changing comments, as well as renaming variables to make the code more readable.

**Key Principles Learned Here:**

* **Less is often more:** Sometimes *removing* a comment can make the code much more readable. You don't need a comment to explain something obvious (e.g., putting `# printing the number of hours` next to `print(hours)` is redundant).
* **Self-commenting names:** It is always better to give variables readable, descriptive names than to use a bad name and explain it with a comment. (e.g., change `a = 2` to `hours = 2`).
* **Accuracy is critical:** A comment containing wrong or incorrect information is worse than no comment at all. Never do that on purpose.
* **Activating code:** Comments are often used to disable code. Uncommenting lines is part of the debugging and testing process.

#### Solution: Refactoring the Code

Here is how you can clean up the messy code provided in the lab to make it professional:

**Original Bad Code:**

```python
#this program computes the number of seconds in a given number of hours
# this program has been written two days ago

a = 2 # number of hours
seconds = 3600 # number of seconds in 1 hour

print("Hours: ", a) #printing the number of hours
# print("Seconds in Hours: ", a * seconds) # printing the number of seconds in a given number of hours

#here we should also print "Goodbye", but a programmer didn't have time to write any code
#this is the end of the program that computes the number of seconds in 3 hour

```

**Improved Clean Code:**

```python
# This program computes the number of seconds in a given number of hours.

hours = 2 
seconds_in_hour = 3600 

print("Hours: ", hours)
print("Seconds in Hours: ", hours * seconds_in_hour) 

print("Goodbye")
# End of program.

```

**What we improved:**

1. Changed the ambiguous variable `a` to the self-commenting name `hours`.
2. Changed `seconds` to `seconds_in_hour` for clarity.
3. Removed all the redundant inline comments.
4. Uncommented the calculation line so the program actually does its math.
5. Replaced the lazy comment about missing code with the actual `print("Goodbye")` command.
6. Fixed the final comment, which incorrectly stated "3 hours" instead of "2".

---

## || SECTION 2.6 – Interaction with the user || [[#INDICE 📋|📋]]

### 2.6.1 The input() function

Until now, our programs have only sent data _out_ to the console using `print()`. Now we introduce its mirror reflection: the `input()` function.

- `print()` sends data **to** the console.
    
- `input()` gets data **from** the console.
    

Virtually all programs read and process data. A program that doesn't get user input is a "deaf" program.

#### How it works

When Python encounters the `input()` function, it switches the console to **input mode**.

1. The program pauses execution and shows a blinking cursor.
    
2. It waits for the user to type something on the keyboard and hit the `Enter` key.
    
3. All the entered data is then **sent to your program**.
    

**Crucial Step:** You must assign the result of the `input()` function to a variable. If you miss this step, the data the user entered will be permanently lost.

**Example:**

``` Python
print("Tell me anything...")
anything = input()
print("Hmm...", anything, "... Really?")
```

In this example, whatever the user types while the cursor is blinking is captured and stored inside the variable named `anything`.

---

### 2.6.2 The input() function with an argument

The `input()` function can actually prompt the user without needing any help from a separate `print()` function. You can invoke the `input()` function with **one argument**: a string containing a message. 

```python
anything = input("Tell me anything...") print("Hmm...", anything, "...Really?")
```

**How it works:**

- The message string is displayed on the console _before_ the user is given an opportunity to enter anything.
    
- Then, the `input()` function pauses the program and waits for the user's keystrokes.
    

This variant simplifies the code and makes it much clearer by combining the prompt and the data collection into a single line.

---

### 2.6.3 The result of the input() function

It is vital to understand what kind of data the `input()` function actually produces.

- **The Absolute Rule:** The result of the `input()` function is **always a string**.
    
- It captures all the characters the user enters from the keyboard as plain text, even if the user types digits. **It is never an integer or a float**.
    

Because the result is a string, **you must not use it as an argument in any arithmetic operation**. You cannot square it, divide it, or add it to a number as if it were a mathematical value.

### 2.6.4 The input() function – prohibited operations

Since the `input()` function **always returns a string**, using its result directly in mathematical operations is strictly prohibited.

Look at this code example:

```Python
anything = input("Enter a number: ")
something = anything ** 2.0
```

If you run this code and type `5`, the program will crash and produce a **TypeError**:

`TypeError: unsupported operand type(s) for or pow(): 'str' and 'float'`

**Why did it crash?**

- Even though you typed a number, Python captured it as text (the string `"5"`).
    
- The error message explains that you tried to apply the exponentiation operator () to a string (`'str'`) and a float (`'float'`).
    
- Just as you cannot mathematically calculate the value of the text `"to be or not to be"` raised to the power of 2, Python cannot mathematically square the text `"5"`.
    

> [!info] The Next Step
> 
> Have we fallen into a deadlock? No. There is a built-in solution to easily fix this issue by converting the text back into a number.

---

### 2.6.5 Type casting (type conversions)

To solve the problem of `input()` always returning strings, Python offers two simple functions that convert data from one type to another.

These functions are self-commenting:

- **`int()`**: Takes one argument (e.g., a string) and tries to convert it into an integer.
    
- **`float()`**: Takes one argument (e.g., a string) and tries to convert it into a floating-point number.
    

> [!warning]-
>  The Crash Risk If the function cannot logically convert the text into a number (for example, if the user types the word "hello" instead of a number), the conversion fails and the whole program will crash.

#### The "Nesting" Technique

You don't need to save the string in a variable first and then convert it in a second step. You can invoke these functions by passing the `input()` results **directly** into them.

**Example:**

```Python
anything = float(input("Enter a number: "))
something = anything ** 2.0
print(anything, "to the power of 2 is", something)
```

**How the data flows:**

1. The `input()` function runs first, asking the user for a number. Let's say the user types `5`.
    
2. `input()` returns the string `"5"`.
    
3. The `float()` function immediately takes that `"5"` and converts it into the number `5.0`.
    
4. The number `5.0` is finally stored in the `anything` variable, ready to be safely used in math operations.

---

### 2.6.6 More about input() and type casting

Having a team consisting of the trio `input()`, `int()`, and `float()` opens up lots of new possibilities. You can now write complete, interactive programs that accept numeric data from the user, process it mathematically, and display the results.

Let's rebuild our previous Pythagorean theorem program, but this time we will ask the user to provide the lengths of the triangle's legs:

```Python
leg_a = float(input("Input first leg length: "))
leg_b = float(input("Input second leg length: "))
hypo = (leg_a**2 + leg_b**2) ** .5
print("Hypotenuse length is", hypo)
```

> [!info]- Note
> Currently, this program is a bit primitive. It will happily calculate a result even if the user inputs negative values, which makes no geometric sense. We will learn how to make the program react to errors and make decisions later).

#### Optimizing Code: Removing Intermediate Variables

In the code above, the `hypo` variable is used for only one purpose: to temporarily save the calculated value before immediately printing it on the next line.

Since the `print()` function accepts full mathematical expressions as its arguments, you can skip the intermediate variable entirely and calculate the result directly inside the `print()` statement.

Here is the shortened, optimized version:

```Python
leg_a = float(input("Input first leg length: "))
leg_b = float(input("Input second leg length: "))
print("Hypotenuse length is", (leg_a**2 + leg_b**2) ** .5)
```

---

### 2.6.7 String operators

The `+` and `*` operators have a secret second life. We know them as addition and multiplication for numbers, but they can also handle strings in a very specific way.

#### The Concatenation Operator (`+`)

When the `+` sign is applied to **two strings**, it becomes a **concatenation operator**.

- **What it does:** It simply "glues" (concatenates) two strings together into one.
    
- **Rule:** Both arguments _must_ be strings. You cannot mix types (e.g., you cannot add a string and an integer).
    
- **Not Commutative:** Unlike math, order matters! `"ab" + "ba"` is `"abba"`, which is completely different from `"ba" + "ab"` (`"baab"`).
    
**Example:**

```Python
fnam = input("May I have your first name, please? ")
lnam = input("May I have your last name, please? ")
print("Your name is " + fnam + " " + lnam + ".")
```

_(Notice how we use `+ " " +` to manually add a space between the first and last name!)_

#### The Replication Operator (`*`)

When the `*` asterisk is applied to **a string and a number** (the order doesn't matter), it becomes a **replication operator**.

- **What it does:** It replicates (repeats) the string the number of times specified by the integer.
    
**Examples:**

- `"James" * 3` gives `"JamesJamesJames"`
    
- `3 * "an"` gives `"ananan"`
    
- `5 * "2"` gives `"22222"` _(Notice it does NOT equal 10, because "2" is text!)_
    
> [!warning]- 
> Negative Replication A number less than or equal to zero produces an **empty string** (e.g., `"Hello" * 0` results in `""`).

**Example: Drawing shapes with strings** You can combine concatenation and replication to create ASCII art!

```Python
print("+" + 10 * "-" + "+")
print(("|" + " " * 10 + "|\n") * 5, end="")
print("+" + 10 * "-" + "+")
```
_(This code uses replication to avoid typing 10 dashes or spaces manually, drawing a neat little box)_

---

### 2.6.8 Type conversions once again: the str() function

You already know how to use `int()` and `float()` to convert a string into a number. But data conversion is a two-way street.

You can also **convert a number into a string** using the `str()` function.

- **Syntax:** `str(number)`
    
- **Safety:** Unlike converting strings to numbers (which can crash your program if the text contains letters), converting a number into a string is **always possible and perfectly safe**.
    

#### Practical Use Case: String Concatenation

Why would you want to convert a number into text? The most common reason is to concatenate (glue) it together with other text using the `+` operator.

Let's look at the right-angle triangle program one last time:

```Python
leg_a = float(input("Input first leg length: "))
leg_b = float(input("Input second leg length: "))

# Using str() to concatenate a single string, instead of using commas
print("Hypotenuse length is " + str((leg_a**2 + leg_b**2) ** .5))
```

**What changed here?**

Previously, we used commas inside the `print()` function to separate the text literal from the numeric variable. By wrapping our complex math calculation inside the `str()` function, we successfully convert the final numeric answer into text.

Because both parts are now recognized as strings by Python, we can safely use the `+` concatenation operator to merge them and **pass the whole result to the `print()` function as one single string**, completely forgetting about the commas.

---

### 2.6.9 LAB: Simple input and output

**Scenario** The goal of this lab is to build a simple calculator. The program must ask the user for two numeric values, evaluate the results of the four basic arithmetic operations (addition, subtraction, multiplication, and division), and print them to the console.

#### Solution & Code Breakdown

Here is the complete code to solve the lab:

```Python
# Ask the user for input and immediately convert it to a float
a = float(input("Enter first value: "))
b = float(input("Enter second value: "))

# Perform the math directly inside the print() functions
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

print("\nThat's all, folks!")
```

**Key Takeaways:**

- **Efficiency:** By nesting `input()` inside `float()`, we save lines of code and ensure the data is immediately ready for math.
    
- **Inline Math:** We don't need to create variables like `add_result = a + b`. We can just put the expression `a + b` directly inside the `print()` function.
    
- **The Division by Zero Risk:** If a user enters `0` for the second value (`b`), the program will crash on line 6 with a `ZeroDivisionError`. The lab explicitly tells us not to worry about protecting the code from this _for now_, but it's an important vulnerability to keep in mind.

---

### 2.6.10 LAB: Operators and expressions

**Scenario**

The goal of this lab is to translate a complex, nested mathematical fraction into a valid Python expression, being very careful with operator priorities and parentheses.

**The Formula:**

$$y = \frac{1}{x + \frac{1}{x + \frac{1}{x + \frac{1}{x}}}}$$

#### Solution & Code Breakdown

To solve this, you must build the expression from the "inside out" or "top to bottom", ensuring that every denominator is fully enclosed in parentheses so it calculates _before_ the division happens.

Here is the correct Python translation:

```Python
x = float(input("Enter value for x: "))

# Careful nesting of parentheses is required here
y = 1.0 / (x + 1.0 / (x + 1.0 / (x + 1.0 / x)))

print("y =", y)
```

**Key Takeaways:**

- **Parentheses are crucial:** Without them, Python would divide `1.0` by `x` first, and then add the rest, completely destroying the logic of the nested fraction.
    
- **Using Floats (`1.0`):** Writing `1.0` (or just `1.`) instead of `1` is a good habit to explicitly force floating-point math, matching the `float()` cast of the `x` variable.
    

**Test Cases:**

If you wrote the formula correctly, it will perfectly match these expected outputs:

- Input: `1` $\rightarrow$ _Output:_ `y = 0.6000000000000001`
    
- Input: `10` $\rightarrow$ _Output:_ `y = 0.09901951266867294`
    
- Input: `100` $\rightarrow$ _Output:_ `y = 0.009999000199950014`
    
- Input: `-5` $\rightarrow$ _Output:_ `y = -0.19258202567760344`

---

### 2.6.11 LAB: Operators and expressions – 2

**Scenario** The goal of this lab is to write a program that evaluates the **end time** of an event. You are given a start time (in hours and minutes) and a duration (in minutes). The duration can be arbitrarily large, meaning the event could last for hours or even days.

**The Math Logic:** To solve this, you need to remember how clocks work:

- Minutes wrap around every 60 (from 59 back to 0).
    
- Hours wrap around every 24 (from 23 back to 0). This "wrapping" behavior makes the **modulo (`%`)** and **integer division (`//`)** operators the perfect tools for the job.
    
#### Solution & Code Breakdown

Here is the step-by-step mathematical solution translated into Python:

```Python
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
```

**Key Takeaways:**

- **`mins // 60` (Integer Division):** This extracts how many _full hours_ are hidden inside a large number of minutes (e.g., 125 minutes // 60 = 2 extra hours).
    
- **`mins % 60` (Modulo):** This keeps only the remainder after dividing by 60, perfectly simulating how a clock resets at 60 minutes (e.g., 125 minutes % 60 = 5 minutes left over).
    
- **`hour % 24` (Modulo):** Ensures that if the total hours go above 23 (e.g., spanning into the next day), the clock loops back around correctly.

---
---
## || Go back to INDEX -> || [[#INDICE 📋|📋]]

# Cheat Sheet

#### 1. The `print()` Function & Formatting

- **Purpose:** Takes arguments, formats them, and sends them to the standard output (your console). It always returns `None`.
- **Arguments:**
    - **Positional Arguments:** Read by Python from left to right.
    - **Keyword Arguments:** Must be placed _after_ all positional arguments.
        - `end`: Changes what is printed at the very end of the string (default is `\n` for a newline, but can be changed to an empty string `""` to prevent going to a new line).
        - `sep`: Changes the separator between multiple arguments (default is a space).
- **Escape Characters (`\`):** The backslash changes the meaning of the character next to it.
    - `\n`: Creates a newline.
    - `\\`: Prints a literal backslash.

#### 2. Literals (Data Types)

A literal is data whose value is determined by the literal itself (e.g., `123` is a literal, but `x` is a variable).

- **Integers (Whole Numbers):** Can be written with underscores for readability (e.g., `11_111`), but never commas or spaces. Octal numbers start with `0o` and Hexadecimal numbers start with `0x`.
- **Floats (Decimals):** Must use a point `.`, never a comma. You can use scientific notation with `e` or `E` (e.g., `3e8`).
- **Strings (Text):** Must be delimited by single (`'`) or double (`"`) quotes. You can escape inner quotes using `\"`.
- **Booleans:** Used to represent truthfulness. The only two values are `True` and `False` (they must be capitalized).

#### 3. Math Operators

- `+` (Addition) and `-` (Subtraction).
- `*` (Multiplication).
- `/` (Standard Division): **Always** returns a float.
- `//` (Integer/Floor Division): Returns an integer and always rounds down to the lesser integer.
- `%` (Modulo/Remainder): Returns the leftover value after division.
- `**` (Exponentiation): Calculates the power of a number.
- **Priority & Binding:** Parentheses `()` override all rules. Next is `**`, then `* / // %`, and finally `+ -`. Most evaluate left-to-right, but exponentiation (`**`) evaluates right-to-left.

#### 4. Variables

- **Creation:** A variable is automatically created the moment you assign a value to it using the `=` sign.
- **Naming Rules:** Can only contain letters, digits, and underscores (`_`). Must not start with a digit. They are case-sensitive.
- **Reserved Keywords:** You cannot name a variable using any of Python's 33 reserved words (e.g., `True`, `if`, `import`).
- **Shortcut Operators:** Expressions like `x = x + 2` can be shortened to `x += 2`.

#### 5. User Input & Type Casting

- **The `input()` function:** Pauses the program to read data from the console. It can take an optional prompt message (e.g., `input("Enter your name: ")`).
- **The Golden Rule of Input:** `input()` **always** returns a string. You cannot use its raw result in math operations.
- **Type Casting:** Converts data types to make math possible.
    - `int(string)`: Converts text to an integer.
    - `float(string)`: Converts text to a float.
    - `str(number)`: Converts a number to a string (useful for printing).
- **String Operators:** The `+` operator glues (concatenates) two strings together, while the `*` operator replicates a string a given number of times.

#### 6. Comments

- Comments start with a `#` and are completely ignored by Python at runtime.
- They are best used for explaining complex code, or temporarily "commenting out" lines of code while debugging.
- **Best Practice:** Use "self-commenting" variable names (like `square_area`) instead of vague names with long comments.

---
---
