
# INDICE 📋

> Click the clipboard emoji you find beside the section titles to return here :D || Only works if using Obsidian!

## Section 1

- [[#1.1.1 How does a computer program work]]
- [[#1.1.2 Natural languages vs. programming languages]]
- [[#1.1.3 What makes a language?]]
- [[#1.1.4 Machine language vs. high-level language]]
- [[#1.1.5 Compilation vs. Interpretation]]
- [[#1.1.6 What does the interpreter do?]]
- [[#1.1.7 Compilation vs. Interpretation – Advantages and Disadvantages]]
---
## Section 2

- [[#1.2.1 Python – a tool, not a reptile]]
- [[#1.2.2 Who created Python?]]
- [[#1.2.3 A hobby programming project]]
- [[#1.2.4 What makes Python so special?]]
- [[#1.2.5 Python rivals?]]
- [[#1.2.6 Where can we see Python in action?]]
- [[#1.2.7 Why not Python?]]
- [[#1.2.8 There is more than one Python]]
- [[#1.2.9 Python implementations]]
---
## Section 3

- [[#1.3.1 Begin your Python journey]]
- [[#1.3.2 How to download, install, and configure Python]]
- [[#1.3.3 Starting your work with Python]]
- [[#1.3.4 Your very first program before your first program...]]
- [[#1.3.5 How to spoil and fix your code]]

---
## Other links
 
- [[#Cheat Sheet]]
- [[#Modulo 1 Risultato Test]]

# Modulo 1
---
## || SECTION 1.1 - Introduction to Programming || [[#INDICE 📋|📋]]

### 1.1.1 How does a computer program work?

A program makes a computer usable, without one it's just an object.
Computers are able to perform very complex tasks, but this ability is not innate.

Imagine that you want to know the average speed you've reached during a long journey. You know the distance, you know the time, you need the speed.

The computer is not aware of such things as distance, speed, or time. Therefore, it is necessary to instruct the computer to:

- accept a number representing the distance;
- accept a number representing the travel time;
- divide the former value by the latter and store the result in the memory;
- display the result (representing the average speed) in a readable format.

*These four simple actions form a **program**.*

These are not the only actions a computer can understand but enough to be translated into a **"Language"**

**Language is the keyword**

---
### 1.1.2 Natural languages vs. programming languages

A Language is a means and a tool for expressing and recording thoughts.
Computers have their own language, too, called **machine** language, which is very rudimentary. It responds to predetermined set of *known* commands (like a well trained dog).

A complete set of known commands is called an **instruction list**, sometimes abbreviated to **IL**.

> Note: machine languages are developed by humans. No computer is currently capable of creating a new language.

These languages are called **natural languages**.

**Natural Languages (Human-to-Human)**

Natural languages are the ones we use to communicate with each other, like Italian or English.
- **They are flexible:** think about your language exchange sessions. Humans have intuition and can understand context.
    
- **They evolve organically:** new words are created naturally every day, and old ones fade away without any strict "rules" committee deciding it.
  
**Programming Languages (Human-to-Machine)**

Computers, as the text points out, are "devoid of intelligence." They are just extremely fast followers of instructions.

- **They are completely rigid:** When you are writing SQL queries for a database project—like organizing records for a pill monitoring system—or writing JavaScript for a web app, the computer has zero intuition. If you miss a single semicolon, misspell a command, or use an unexpected join, the computer won't guess what you meant; the program will just crash or fail.
    
- **They rely on predetermined lists:** A computer only understands a very specific, unchanging set of commands called an **Instruction List (IL)**. Programming languages were intentionally invented by humans to translate what we want the computer to do into these strict, rudimentary instructions.

|**Feature**|**Natural Language (e.g., Italian)**|**Programming Language (e.g., JavaScript, SQL)**|
|---|---|---|
|**Audience**|Humans|Computers / Machines|
|**Flexibility**|**High** (handles mistakes, slang, and implied meanings)|**Zero** (requires exact syntax and perfect logic)|
|**Evolution**|Evolves naturally and organically over time|Invented and updated deliberately by human engineers|
|**Ambiguity**|Can be vague; relies on context|Must be 100% explicit and literal|

---
### 1.1.3 What makes a language?

We can say that each language (machine or natural, it doesn't matter) consists of the following elements:

> [!info]- an **alphabet**
> a set of symbols used to build words of a certain language (e.g., the Latin alphabet for English, the Cyrillic alphabet for Russian, Kanji for Japanese, and so on)

> [!info]- an **lexis**
> aka a dictionary / set of words the language offers.
> E.s = "computer" is from English while "chat" is both from English and French but have different meanings

> [!info]- an **syntax**
> a set of <u>rules</u> used to determined if a certain string of words do form a **valid** sentence

> [!info]- an **semantics**
> a set of <u>rules</u> used to determine if a certain phrase **makes sense**

---
### 1.1.4 Machine language vs. high-level language

The IL is, in fact, **the alphabet of a machine language**. It's the computer's mother tongue.

It's not as developed as a human mother tongue, so we need a common language between the two to be a **"bridge"**.

This language needs to "allow" humans to write their programs, but also give the possibility to a computer to execute that program. One that is more complex that a machine language yet simpler than natural language.

These languages are called **High-level language**.

They use human-readable words and symbols, making it much easier for us to write complex instructions that a computer can eventually understand and execute.

A program written in a high-level programming language is called a **Source Code**.
The <u>file</u> containing a source code is called a **Source File**.

---
### 1.1.5 Compilation vs. Interpretation

**Computer programming** is the act of  **composing** the selected programming language's elements in the order that will cause the desired effect (which differs because it's up to the programmer's imagination, knowledge and experience.)

Of course the composition has to follow what we said in the point [[#1.1.3 What makes a language?]].

If the programmer makes a mistake according to the 4 rules above, it can cause the program to **become completely useless**.

How do we make the computer execute the program? you need to render your program into machine language. Luckily the "translation" is done by the computer itself, making the process fast and efficient.

There are two different ways of **transforming a program from a high-level programming language into machine language**:

> [!info]- **COMPILATION**
> – the source program is translated once (however, this act must be repeated each time you modify the source code) by getting a file (e.g., an _.exe_ file if the code is intended to be run under MS Windows) containing the machine code. Now you can distribute the file worldwide; the program that performs this translation is called a **compiler** or **translator**.

> [!info]- **INTERPRETATION**
> – you (or any user of the code) can translate the source program each time it has to be run. The program performing this kind of transformation is called an **interpreter**, as it interprets the code every time it is intended to be executed. It also means that you cannot just distribute the source code as-is, because the end-user also needs the interpreter to execute it.

|**Feature**|**Compilation**|**Interpretation**|
|---|---|---|
|**When Translation Happens**|The source program is translated just once.|The source program is translated every time it needs to be run.|
|**Software Tool Used**|A **compiler** or **translator** performs the translation.|An **interpreter** performs the translation.|
|**What is Produced**|Creates a separate file containing machine code (e.g., an _.exe_ file for Windows).|No separate executable file is created; the source code is translated on the fly.|
|**Distribution**|The resulting machine code file can be easily distributed worldwide.|You cannot simply distribute the source code as-is.|
|**End-User Requirements**|The user only needs the executable file to run the program.|The end-user must also have an interpreter to execute the code.|
|**Handling Modifications**|The translation act must be repeated every time the source code is modified.|The user translates the current source program each time it is run.|
Due to some very fundamental reasons, a particular high-level programming language is designed to fall into one of these two categories.

There are very few languages that can be both compiled and interpreted.

---
### 1.1.6 What does the interpreter do?

Think of an interpreter as a live translator reading a script to an audience. They don't memorize the whole thing and translate it beforehand; They just read it line by line as you go, acting it out in real-time.

### **Pure Text Only**

Programs are just plain text files. When you write code—like the JavaScript used to power dynamic web applications—the computer doesn't care about the fonts, colors, or visual formatting your code editor displays. The interpreter only reads the raw characters.

1. **The "Read-Check-Execute" Cycle**
	- **Read:** It looks at the current line.
    
	- **Check:** It verifies the grammar and makes sure there are no rule-breaking mistakes.
    
	- **Execute:** It performs the action requested. _(Then, it moves down to the next line and repeats the cycle)._

2. **Error Handling (The Crash):

	- **Partial Execution:** A program might execute the first 99 lines perfectly, but if there is a fatal error on line 100, the program will crash right there.

	- **Immediate Stop:** The interpreter stops immediately upon finding an error and throws an error message.

	- **Misleading Clues:** Sometimes the error message points to where the interpreter *failed*, rather than the root cause of the mistake (which might be located a few lines earlier in the code). 

Neither compilers nor interpreters are objectively "better" than the other. An interpreter translates and acts on the fly, while a compiler translates the entire document before running anything at all.

***

### 1.1.7 Compilation vs. Interpretation – Advantages and Disadvantages

When choosing between compiled and interpreted languages, there are distinct advantages and disadvantages based on speed, distribution, and hardware.

#### Compilation
Translating the entire source code into machine code *before* it is run.

1. **Advantages (🟢):**
	- **Speed:** Execution of the translated code is usually much faster.
	- **Independence:** The end-user does not need the compiler installed to run the program.
	- **Code Secrecy:** The translated code is in unreadable machine language, likely protecting your original programming tricks and logic from being copied.

2. **Disadvantages (🔴):**
	- **Slow Translation:** The compilation process itself is time-consuming. You may not run code immediately after making a quick change.
	- **Hardware Specific:** You need a different compiler for every different hardware platform you want the code to run on (e.g., Windows vs. Mac).

#### Interpretation
Translating the source code on the fly, line-by-line, as the program runs.

1. **Advantages (🟢):**
	- **Instant Execution:** You can run the code the second you finish writing it. There is no waiting for a translation phase.
	- **Cross-Platform:** The code remains in its original programming language. You can run the exact same code on totally different computers, as long as they have the interpreter installed.

2. **Disadvantages (🔴):**
	- **Slower Speed:** Execution is slower because the computer has to share its processing power with the interpreter acting as a live translator.
	- **Dependency:** Both the developer *and* the end-user must have the interpreter installed on their machine to run the code.

#### Python Context

- **Language Type:** Python is an **interpreted language**. It inherits all the pros and cons of the interpretation model.

- **Requirement:** To run Python code, you must have the **Python interpreter** installed (fortunately, it is completely free).

- **Terminology:** Because of historical reasons, interpreted languages are often referred to as **scripting languages**, and the programs written in them are called **scripts**.

---
---
## || SECTION 1.2 – Introduction to Python || [[#INDICE 📋|📋]]

### 1.2.1 Python – a tool, not a reptile

**What is Python?**

Python is a widely-used, high-level programming language meant for general-purpose tasks. As we learned earlier, it is an _interpreted_ language, and it is also object-oriented.

> Note: The Origin of the Name is not after the reptile, but after the old BBC comedy series **Monty Python's Flying Circus**. Since is considered one of the two fundamental nutrients to a programmer (the other being pizza), Python's creator named the language in honor of the TV show.

---
### 1.2.2 Who created Python?

![[guido.png|right|250]]Python is in fact a **1** person work, most programming languages are in fact developed and published by large companies employing lots of professional. This makes Python and exception.

There are not many languages whose authors are known by name but Python was created by a man born in the Netherlands named: **Guido van Rossum**. Of course he didn't developed and evolved all the python components himself, the credits can also go to the work of thousand of programmers (many anonymous), testers, users (many not IT specialists) and enthusiasts who especially helped with spreading Python worldwide. But the very *fist idea* came to one head, Guido's.

---
### 1.2.3 A hobby programming project

Python actually began in December 1989 as a simple Christmas "hobby" project. Its creator, Guido van Rossum, just wanted something to keep himself busy while his office was closed for the holidays.

Guido van Rossum defined his goals for Python:
	- an **easy and intuitive** language just as powerful as those of the major competitors;
	- **open source**, so anyone can contribute to its development;
	- code that is as **understandable** as plain English;
	- **suitable for everyday tasks**, allowing for short development times.

Today, it is clear he succeeded. Python has grown from a holiday distraction into a mature, highly trusted tool and remains one of the most popular programming languages in the world.

---
### 1.2.4 What makes Python so special?

**Why Python?**

Python stands out for being incredibly user-friendly across the board:

- **Easy to learn:** It takes less time to pick up than many other languages, letting you start programming faster.
    
- **Easy to teach:** Teachers can focus on core programming concepts rather than wasting time explaining complicated, strange rules.
    
- **Easy to use and read:** Writing new software is faster, and reading code written by other people is much easier to understand.
    
- **Easy to get:** It is completely free, open-source, and works on multiple different platforms.

---
### 1.2.5 Python rivals?

Python has two direct competitors in the scripting language space:

- **Perl:** Authored by Larry Wall, this language is older, more traditional, and leans conservative (similar to classic C-based languages).
    
- **Ruby:** Authored by Yukihiro Matsumoto, this language is the opposite—highly innovative and packed with fresh ideas.
    
Ultimately, Python sits comfortably right in the middle of these two extremes.

---
### 1.2.6 Where can we see Python in action?

Python is quietly working behind the scenes in many everyday technologies. It powers complex **internet services** like search engines, social media platforms, and cloud storage.

Beyond the web, Python is increasingly used to build everyday **applications and software development tools**.

Furthermore, professionals across various fields rely heavily on it; scientists are adopting Python over expensive proprietary software, and IT testers use it to run automated, repeatable testing procedures.

---
### 1.2.7 Why not Python?

- **Low-level programming**: if you want to implement an extremely effective driver or graphical engine, you wouldn't use Python;
- **Applications for mobile devices**: although this territory is still waiting to be conquered by Python, it will most likely happen someday.

---
### 1.2.8 There is more than one Python

### **The Two Pythons**

There are two main versions of Python in the programming world: **Python 2** and **Python 3**.

Think of them like two very similar dialects of the exact same language. If you look at them from a distance, they look almost identical, but when you look closely, they are actually completely different languages. Because of this, they are entirely incompatible with each other. A program written in Python 2 will not work in a Python 3 environment, and vice versa.

### **Python 2 (The Old Version)**

Python 2 is the older version of the language. Its means no major new features are being added. However, it still gets regular updates to fix bugs and security issues.

Even though it is old, it is still very much alive today because there are simply too many existing programs built with it. You might wonder why people do not just translate these old programs into Python 3. The truth is that translating them requires manual rewriting, which is expensive, time-consuming, and risky because it might introduce new bugs. Instead, people usually just leave those old, functioning programs alone.

### **Python 3 (The Current Version)**

Python 3 is the current, actively evolving version of the language. If you are starting a brand new project, or learning to code today, you should always use Python 3.

As Python 3 continues to grow, it gets updated with new releases (like version 3.6 or 3.9). The great news is that Python 3 is "backward compatible". This means that code written for an older version of Python 3 will still work perfectly fine on the newest versions of Python 3.

---
### 1.2.9 Python implementations

There is not just one single "Python" out there; there are actually several different versions built for specific jobs.

**CPython** is the "normal" or official version. It is managed by Python's creator and the official Python community. It was built using an older programming language called "C", which is great because it allows CPython to run on almost any computer platform in the world. Whenever someone just says "Python", they are almost always talking about CPython.

**Cython** is the version you use when you need raw speed. Python is very easy to write, but it can be extremely slow when doing heavy math. Cython fixes this by automatically translating your easy Python code into complicated "C" code so that it runs lightning fast.

**Jython** is Python written in the "Java" programming language. It is used when developers want to add Python's flexibility into massive systems that are already built entirely in Java. Just keep in mind that Jython currently only works with the older Python 2 standard.

**PyPy** is literally "Python written inside of Python". Instead of being for everyday programming, it is mostly a tool used by Python developers to easily test out new features before adding them to the main language.

**MicroPython** is a tiny, highly efficient version of Python 3. It is built specifically to run on microcontrollers, which are the tiny, low-level computer chips used in small hardware projects and circuit boards.

---

## || SECTION 1.3  – Downloading and Installing Python || [[#INDICE 📋|📋]]

### 1.3.1 Begin your Python journey

**How to Get Python**

Getting your own copy of Python 3 simply depends on the operating system your computer uses. 

#### For Linux Users
If you are on a Linux machine, there is a very good chance Python is already installed on your computer. This is because many core parts of the Linux system, such as graphical environments and package managers, actually use Python behind the scenes to run. 

To check if you already have it, just open up your terminal or console and **type the following command**:

```
python3
```

Hit *Enter* and wait. If you see a welcome message pop up that shows your Python version (for example, `Python 3.4.5`) followed by a `>>>` prompt, you are completely done and do not have to do anything else!. 

If it turns out Python 3 is missing, you just need to use your Linux package manager to install a new package named `python3`. You can check your specific Linux documentation if you need help figuring out how to use the package manager.

#### For Non-Linux Users (Windows, Mac, etc.)
If you are not using Linux, the process is incredibly straightforward. You just need to download a copy of Python directly from their official website: https://www.python.org/downloads/.

***

### 1.3.2 How to download, install, and configure Python

**Downloading and Installing Python**

When you visit the official Python website, your internet browser will automatically detect whether you are using a Windows or Mac computer. All you need to do is click on **Python 3**, and the site will automatically give you the newest version.

#### For Windows Users

* Open the downloaded `.exe` file and follow the setup instructions.
* You can leave almost all the default installation settings exactly as they are, with **one very important exception**.
* You must find and check the box that says **"Add Python 3.x to PATH"**. Checking this box will make your programming experience much easier later on.

#### For macOS Users

* Your Mac might actually already have an older version (Python 2) preinstalled on it. 
* Because we are working with the newer version, you still need to go to the website, download the correct `.pkg` file, and install Python 3 yourself.

***
### 1.3.3 Starting your work with Python

**Getting Started: Your Basic Coding Tools**

Once you have Python 3 installed, you will need a few basic tools to start actually writing and running your code. 

#### The 3 Core Tools You Need
*   **An Editor:** A dedicated place to write your code. It has special features to help you write code that basic text programs on your computer do not offer.
*   **A Console:** A tool used to launch the code you just wrote, or to forcefully stop it if it gets out of control.
*   **A Debugger:** A tool that lets you launch your code step-by-step so you can inspect exactly what is happening at every single moment of execution.
#### Meet IDLE
The standard Python 3 installation actually comes with a simple but extremely useful application that provides these components, called **IDLE**. 

*   IDLE is an acronym that stands for **Integrated Development and Learning Environment**.
*   You can check if everything works right now by navigating through your computer's OS menus, finding "IDLE" under Python 3.x, and launching it.

***
### 1.3.4 Your very first program before your first program...

**Writing Your First Python Program**

Writing your first program in IDLE is a simple, step-by-step process. Here is exactly how to do it:

#### Step 1: Open the Editor Window
When you first open IDLE, you start in the **Shell window**. To write a program, you need a blank canvas.
* In the top menu, click **File** -> **New file**.
* A new, blank window will pop up. This is your **Editor window**, and its only job is to be the place where you type your code.

#### Step 2: Save and Name Your File
It is a good habit to save your file before you start typing.
* In your new blank Editor window, click **File** -> **Save as...**
* Pick an easy-to-find spot to save it (like your Desktop) and type a simple name (like `snake`).
* **Important:** Do not try to type out the file extension yourself. Just type the name and click save. The system will automatically save it as a `.py` file, which is the exact format Python needs to read it.

#### Step 3: Write Your Code
Now, type this exact line of text into your Editor window:

`print("Hisssssss...")`

* **Important Note on Quotation Marks:** Make sure you use normal, plain, straight quotation marks (`"`). Python will reject your code if you try to use the fancy, curly typographic quotes that advanced word processors like Microsoft Word sometimes use.

#### Step 4: Run Your Program
* Save your file one more time to lock in your code by clicking **File** -> **Save**.
* Now, tell the computer to execute your code by clicking **Run** -> **Run Module** in the top menu.
* Look back at your original Shell window. If you typed everything perfectly, you will see the text `Hisssssss...` print out on the screen. You just ran your first program!

---
### 1.3.5 How to spoil and fix your code

**Breaking and Fixing Your Code**

Once you have written a program, you can easily open it again later by launching IDLE and clicking **File** -> **Open**. To help you avoid mistakes, IDLE will briefly highlight the matching pair whenever you type a parenthesis. 

However, making mistakes is part of programming! Here is what happens when you accidentally break (or "spoil") your code.

#### 1. The Syntax Error (Bad Grammar)
Imagine you accidentally delete the closing parenthesis `)` at the end of your code. 
* When you try to run the program, IDLE will refuse to execute it because it contains a syntax error. 
* A small box will pop up saying there was an "unexpected EOF" (which stands for *end-of-file*). This just means Python reached the end of the document but felt like something was missing (your parenthesis).

#### 2. The Name Error (Unknown Command)
Now imagine you fix the parenthesis, but you accidentally spell `print` wrong by removing the 't' so it says `prin`. 
* When you press *F5* to run the code, Python won't recognize the instruction.
* Because this error happens at a different stage, you won't get a pop-up box; instead, your console window will display a message in red text.

#### How to Read the Red Error Messages
When your console spits out a red error, it is giving you four distinct clues to help you fix it:

* **The Traceback:** This shows the path the code traveled, but you can completely ignore it when writing simple programs.
* **The Location:** This tells you the file name and the specific line number where the error happened. *Note: Python shows the line where it first noticed the problem, so the actual mistake might be slightly earlier in the code*.
* **The Content:** This displays the exact line of bad code.
* **The Error Name:** At the very bottom, it tells you the specific name of the error (like `NameError`) alongside a short explanation of what went wrong.

---
---

## || Go back to INDEX -> || [[#INDICE 📋|📋]]


# Cheat Sheet


#### 1. Programming Language Basics

- **What is a Program?** A set of instructions that tells the computer how to perform tasks.
- **Natural vs. Programming Languages:** Natural languages (like English) are flexible, organic, and rely on context. Programming languages are 100% rigid, require exact syntax, and rely on predetermined Instruction Lists (IL).
- **The 4 Elements of a Language**:
    - **Alphabet:** The set of symbols used.
    - **Lexis:** The dictionary of available words.
    - **Syntax:** Rules determining if a string of words forms a valid sentence.
    - **Semantics:** Rules determining if a valid phrase actually makes sense.
- **High-Level Languages:** Languages that use human-readable words to write source code, bridging the gap between human thought and machine language.

#### 2. Compilation vs. Interpretation

There are two ways to translate high-level code into machine code:

- **Compilation:** Translates the entire source code into an executable file (like an `.exe`) _before_ running.
    - _Pros:_ Fast execution, protects code secrecy.
    - _Cons:_ Slow translation process, hardware-dependent (needs a different compiler for Mac vs. Windows).
- **Interpretation:** Translates the code on the fly, line-by-line, as the program runs.
    - _Pros:_ Instant execution, cross-platform (runs anywhere with the interpreter installed).
    - _Cons:_ Slower execution speed, the end-user must have the interpreter installed.
- **Python is an interpreted language** (often called a scripting language).

#### 3. Python Essentials

- **The Origin:** Created in 1989 by Guido van Rossum as a hobby project. It was named after the comedy series _Monty Python's Flying Circus_.
- **Key Traits:** It is high-level, general-purpose, object-oriented, open-source, and explicitly designed to be easy to read and learn.
- **Python 2 vs. Python 3**:
    - _Python 2:_ The legacy version. No new features are added, but it still exists because many old programs rely on it.
    - _Python 3:_ The current, actively evolving version. It is not backward-compatible with Python 2.
- **Python Implementations**:
    - **CPython:** The standard, official version written in C.
    - **Cython:** Used for translating Python into C for raw speed.
    - **Jython:** Python written in Java for integration into Java systems.
    - **PyPy:** Python written inside Python (used mostly for testing).
    - **MicroPython:** A tiny version built for microcontrollers.

#### 4. Setup, Tools, & Errors

- **Installation:**
    - _Linux:_ Often pre-installed. Check by typing `python3` in the terminal.
    - _Windows/Mac:_ Download from python.org. **Crucial for Windows:** Ensure you check the box that says **"Add Python 3.x to PATH"** during installation.
- **IDLE (Integrated Development and Learning Environment):** The default application included with Python. It contains an Editor (where you write), a Console (where the code runs), and a Debugger (for step-by-step inspection).
- **Your First Program:** `print("Hisssssss...")` (Always use straight quotes `"`, not curly/typographic ones).
- **Common Errors**:
    - **Syntax Error:** Bad grammar (e.g., missing a parenthesis or quoting symbol). The code won't run at all.
    - **Name Error:** Unknown command (e.g., spelling `print` as `prin`). You will get a red error message in the console indicating the location and type of the mistake.

---
---

# Modulo 1 Risultato Test

![[Pasted image 20260622095020.png]]