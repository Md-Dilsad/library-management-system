# Library Book Management System

A console, menu-driven Python program that manages books in a small library: add books, search them, issue them to students, take them back and see reports.

Built for the Python Lab (CS 393) project (Project 2) at Dr. B. C. Roy Engineering College, Durgapur.

## Features

- Add a new book (ID, title, author, number of copies)
- Display all books with total and available copies
- Search a book by ID, title or author (search again and again until you type `cancel`)
- Search books by author only
- Issue one or many books to a student in a single line (e.g. `B101 B102`)
- Return one or many books of a student
- Show books that are not available (all copies issued)
- Show total books and available copies
- Show all currently issued books
- Input checks everywhere: empty input, wrong symbols, wrong numbers, duplicate IDs, unknown books
- Type `cancel` at any prompt to go back to the menu

## How to run

Python 3.13 was used (any Python 3 should work). No extra libraries are needed.

**On your computer**

```
python library.py
```

**On Google Colab**

1. Upload `library.py` or paste the code in a cell.
2. Run the cell and type your choices in the box that appears.

Sample data (3 books) is built into the program, so no extra files are needed.

## Project structure

```
library.py        main program
README.md         this file
flowcharts/       flowchart images of the program logic
```

## Sample books (built in)

| ID   | Title           | Author | Copies |
|------|-----------------|--------|--------|
| B101 | Python Basics   | Ravi   | 3      |
| B102 | Data Structures | Meera  | 2      |
| B103 | Algorithms      | Ravi   | 1      |

## Menu

```
===== LIBRARY BOOK MANAGEMENT SYSTEM =====
1. Add book
2. Display all books
3. Search book (ID / title / author)
4. Issue book
5. Return book
6. Unavailable books
7. Search books by author
8. Total books and available copies
9. Currently issued books
0. Exit
(Tip: type 'cancel' at any prompt to go back to this menu)
```

## Sample outputs

(The menu text is removed from the samples to keep them short.)

### 1. Display all books (option 2)

```
Enter choice: 2
ID    Title            Author   Total Available
-----------------------------------------------
B101  Python Basics    Ravi         3         3
B102  Data Structures  Meera        2         2
B103  Algorithms       Ravi         1         1
```

### 2. Add a book (option 1)

```
Enter choice: 1
Enter book ID: B104
Enter title: introduction to python
Enter author: ravi
Enter number of copies: 2
Book added successfully.
```

Title and author are saved in Title Case and the ID in capital letters.

### 3. Search (option 3)

```
Enter choice: 3
(Search as many times as you like. Type 'cancel' to go back to the menu.)
Enter book ID, title or author (or part of it): python
ID    Title                   Author   Total Available
------------------------------------------------------
B101  Python Basics           Ravi         3         3
B104  Introduction To Python  Ravi         2         2

Enter book ID, title or author (or part of it):
Invalid input: this cannot be empty
Enter book ID, title or author (or part of it): cancel
Back to the menu.
```

### 4. Issue books (option 4)

```
Enter choice: 4
Enter student name: asha das
Enter student roll number: cse1
Type one or more book IDs, e.g.  B101 B102, then press Enter. Type 'cancel' when you are done.
Book ID(s) to issue: b101 b102 b103
  B101: 'Python Basics' issued to Asha Das (roll CSE1). Available copies: 2
  B102: 'Data Structures' issued to Asha Das (roll CSE1). Available copies: 1
  B103: 'Algorithms' issued to Asha Das (roll CSE1). Available copies: 0
Book ID(s) to issue: cancel
Done. 3 book(s) issued to Asha Das.
```

### 5. Currently issued books (option 9)

```
Enter choice: 9
Book ID  Title            Student   Roll
------------------------------------------
B101     Python Basics    Asha Das  CSE1
B102     Data Structures  Asha Das  CSE1
B103     Algorithms       Asha Das  CSE1
```

### 6. Return books (option 5)

```
Enter choice: 5
Enter student roll number: cse1
Books currently issued to this student:
Book ID  Title            Student   Roll
------------------------------------------
B101     Python Basics    Asha Das  CSE1
B102     Data Structures  Asha Das  CSE1
B103     Algorithms       Asha Das  CSE1
Type one or more book IDs to return, e.g.  B101 B102, then press Enter (type 'cancel' to go back to the menu)
Book ID(s) to return: b101
  B101: returned. Available copies: 3
Books currently issued to this student:
Book ID  Title            Student   Roll
------------------------------------------
B102     Data Structures  Asha Das  CSE1
B103     Algorithms       Asha Das  CSE1
Type one or more book IDs to return, e.g.  B101 B102, then press Enter (type 'cancel' to go back to the menu)
Book ID(s) to return: cancel
Done. 1 book(s) returned.
```

### 7. Totals (option 8)

```
Enter choice: 8
Different books (titles): 4
Total copies            : 8
Available copies        : 6
Copies currently issued : 2
```

## Flowcharts

**Main program**

![Main program flowchart](flowcharts/Flowchart%20Main%20Program.png)

**Issue books**

![Issue books flowchart](flowcharts/Flowchart%20Issue%20Books.png)

**Return books (part 1)**

![Return books flowchart part 1](flowcharts/Flowchart%20Return%20Books%20Part%201.png)

**Return books (part 2)**

![Return books flowchart part 2](flowcharts/Flowchart%20Return%20Books%20Part%202.png)

## How the data is stored

- `books` is a dictionary. The key is the book ID and the value is another dictionary with `title`, `author`, `total` and `available`.
- `issued` is a list. Each item is a dictionary with `book_id`, `name` and `roll`.
- Data lives only in memory, so it resets every time the program starts (as the project requires).

## Concepts used

Variables, `input()` and `print()`, `if / elif / else`, `while` and `for` loops, lists, dictionaries, functions, string methods, `try / except`.

## Tools

Python 3.13, Google Colab, Git and GitHub, Mermaid (for flowcharts).

## AI use

AI service used: Claude (by Anthropic).

How AI was used:
- To understand the project requirements and to plan the program structure (data kept in a dictionary and a list, and one function for each menu option).
- Claude wrote the Python code and the comments in it, using the concepts from the course notes. We ran the program in Google Colab and tested it.
- After testing, we reported problems and asked for changes (for example: search again after a wrong or correct search, issuing and returning many books at once, the 'cancel' option, capital letters for titles and names, and showing available copies after each action), and the code was updated.
- To prepare the test cases and to draft the project report. We filled the actual outputs in the test table from our own runs in Google Colab.
- We are using the comments and explanations to understand each part of the code.

All the test results in this README are from the program that we ran ourselves.

## Authors

| Name             | Department | Semester |
|------------------|------------|----------|
| Md Dilsad        | CSE        | 3rd      |
| Mrinmoy Das      | CSE        | 3rd      |
| [Full name of S] | CSE        | 3rd      |

Course: CS393 – Python Lab
Project 2: Library Book Management System
