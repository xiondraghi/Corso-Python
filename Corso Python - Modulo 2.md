# INDICE 📋

> Click the clipboard emoji you find beside the section titles to return here :D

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

---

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

```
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

```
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
    

> [!tip] Naming Convention
> 
> To distinguish ordinary words from function names in documentation or notes, always place a pair of empty parentheses after their names (e.g., the `print()` function), even if that function normally takes arguments.

#### String as the print() function's argument

Look at our previous example:

```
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

```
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

```
print("Hello, Python!")
print("Nicole")
```

#### 2. Experiment: Removing the Quotes

If you remove the double quotes around your name (e.g., `print(Nicole)`), Python will fail to run the code.

> [!error] Resulting Error
> 
> `NameError: name 'Nicole' is not defined`
> 
> **Why?** Without the quotation marks, Python thinks `Nicole` is a variable name or another function, rather than a literal string of text to be printed.

#### 3. Experiment: Removing the Parentheses

If you remove the parentheses but put the double quotes back (e.g., `print"Nicole"`), the code will also fail.

> [!error] Resulting Error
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

```
print("The itsy bitsy spider climbed up the waterspout.")
print("Down came the rain and washed the spider out.")
```

**Observations on Execution**

Running this code provides a good opportunity to make some observations:

- **New Line Output:** The program invokes the `print()` function twice, and you can see two separate lines in the console. This means that `print()` begins its output from a new line each time it starts its execution; you can change this behavior, but you can also use it to your advantage.
    
- **Sequential Execution:** Each `print()` invocation contains a different string as its argument, and the console content reflects it. This means that **the instructions in the code are executed in the same order** in which they have been placed in the source file. No subsequent instruction is executed until the previous one is completed (there are some exceptions to this rule, but you can ignore them for now).

Let's modify the previous example by adding an **empty** `print()` function invocation. It is called "empty" because we haven't delivered any arguments to the function.

```
print("The itsy bitsy spider climbed up the waterspout.")
print()
print("Down came the rain and washed the spider out.")
```

**What happens when you run this code?**

If everything goes right, your console output will have a gap between the two strings.

As you can see, the empty `print()` invocation is not as empty as you may have expected.

- It actually outputs an **empty line**.
    
- Another correct interpretation is that it outputs a **newline**.
    

> [!info] Moving Forward Using an empty `print()` is just one way to produce a newline in the output console. There are other, more advanced ways to achieve this exact same effect, which will be introduced next.

---

### 2.1.8 Python escape and newline characters

#### T


The backslash (`\`) has a very special meaning when used inside strings – this is called the **escape character**.

- It acts as an announcement that the character immediately following it has a different, special meaning.
    
- The word "escape" means that the series of characters in the string briefly "escapes" its normal behavior to introduce something special.
    
#### The Newline Character (`\n`)

If you pair the escape character with the letter `n` (which stands for _newline_), you get `\n`.

- Together, they form a special symbol named a **newline character**.
    
- This symbol urges the console to start a new output line exactly where it is placed.
    
- **Important:** Even though you type two characters (`\` and `n`), Python translates this internally and sees it as **one** single character.
    

**Example Code:**

```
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

```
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

```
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

```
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

```
print("My", "name", "is", "Monty", "Python.", sep="-")
```

> ***Output***: My-name-is-Monty-Python.

> [!info]- Note:
> the sep argument's value may be an empty string, too

#### 3. Mixing Keyword Arguments

Both keyword arguments may be **mixed in one invocation**.

**Example of interaction:**

```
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

```
print("Programming","Essentials","in")
print("Python")
```

**Final Working Code:**

```
print("Programming","Essentials","in", sep="***", end="...")
print("Python")
```

> [!success] How it works
> 
> The first function prints 
> `Programming***Essentials***in...` 
> and leaves the cursor exactly at the end of the dots. The second function immediately catches that cursor and prints `Python`, completing the sentence on a single line!

---

Ecco gli appunti completi e strutturati per questo laboratorio, integrati con la soluzione ufficiale che mi hai fornito. Perfetti per il tuo vault di Obsidian!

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

Python

```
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

Python

```
print("    *\n   * *\n  *   *\n *     *\n***   ***")
print("  *   *\n  *   *\n  *****")
```

**3. Higher (Arrow scaled up)**

Manually adding spaces and asterisks to maintain the proportions of a larger arrow.

Python

```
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

Python

```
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
## || Go back to INDEX -> || [[#INDICE 📋|📋]]

