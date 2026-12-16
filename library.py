# Library Book Management System
# Data is kept in a dictionary and a list while the program runs.
#
# How to read this file:
#   - Lines starting with '#' are comments. Python ignores them.
#   - The file has 3 parts: DATA, FUNCTIONS (one for each menu option),
#     and the MAIN MENU at the bottom that calls those functions.
#   - A comment written ABOVE a block explains the whole block.
#   - A comment written at the END of a line explains that line.
#
# Rule used everywhere: if the user types something wrong inside an option,
# the program asks again. We go back to the menu only when the work is
# finished, or when the user types 'cancel'.

# ===============================================================
# PART 1: DATA
# ===============================================================

# 'books' is a dictionary of dictionaries.
# Key   = book ID (text, e.g. "B101")
# Value = another dictionary with the details of that book.
# 'total' is the number of copies the library owns,
# 'available' is how many are on the shelf right now.
# These 3 books are sample data, so the program is not empty at the start.
books = {
    "B101": {"title": "Python Basics", "author": "Ravi", "total": 3, "available": 3},        # 3 copies, all on the shelf
    "B102": {"title": "Data Structures", "author": "Meera", "total": 2, "available": 2},    # 2 copies, all on the shelf
    "B103": {"title": "Algorithms", "author": "Ravi", "total": 1, "available": 1},          # only 1 copy
}   # end of the 'books' dictionary

# 'issued' is a list. Every time a book is issued, one small dictionary
# is added to it: {"book_id": "B101", "name": "Asha", "roll": "CSE202401"}
# When the book is returned, that dictionary is removed again.
# It starts empty because no book is issued at the beginning.
issued = []

# If the user types this word at any prompt, we go back to the menu.
# It is stored in one variable so that we can change it in one place.
CANCEL_WORD = "cancel"


# ===============================================================
# PART 2A: INPUT HELPERS
# Each helper keeps asking until the input is valid.
# If the user types 'cancel', the helper returns None.
# (None is Python's way of saying "nothing / no value".)
# ===============================================================
def read_id(prompt):
    """Read a book ID or roll number: letters and digits only."""
    while True:                                  # repeat until we return a valid value
        text = input(prompt).strip()             # ask the user; strip() removes spaces at both ends
        if text.lower() == CANCEL_WORD:          # lower() so that "Cancel" and "CANCEL" also work
            return None                          # None tells the caller: user wants to cancel
        text = text.upper()                      # "b101" and "B101" become the same
        if text.isalnum():                       # isalnum() is True if only letters/digits
            return text                          # valid: give the text back to the caller
        print("Invalid input: use only letters and digits (no spaces or symbols)")   # tell the user what is wrong
        # no return here, so the while loop runs again and asks once more


def read_id_list(prompt):                        # prompt = the question shown to the user
    """Read one or more book IDs typed together, e.g. 'b101 b102' or 'b101,b102'.
    Keeps asking until the user types at least one ID (pressing Enter on an
    empty prompt does not work). Returns a list of IDs, or None if the user
    typed 'cancel'.
    It does not check the IDs. issue_one() and return_one() check each ID
    separately, so one wrong ID does not stop the other IDs."""
    while True:                                  # repeat until we return something
        text = input(prompt).strip()             # read the line and remove outer spaces
        if text.lower() == CANCEL_WORD:          # user typed cancel
            return None                          # None means "cancel"
        # Step by step:
        #   replace(",", " ") turns commas into spaces  -> "b101 b102"
        #   upper()           makes capital letters      -> "B101 B102"
        #   split()           cuts at spaces into a list -> ["B101", "B102"]
        ids = text.replace(",", " ").upper().split()
        if ids:                                  # a non-empty list: the user typed something
            return ids                           # give the list back
        print("Invalid input: this cannot be empty")   # user pressed Enter without typing


def read_int(prompt, low=1, high=100000):        # low and high are the smallest and largest allowed numbers
    """Keep asking until the user enters a whole number in range."""
    # low and high have default values, so we can call read_int("...")
    # with just the prompt, or give our own limits.
    while True:                                  # repeat until we return a valid number
        text = input(prompt).strip()             # read the input as text
        if text.lower() == CANCEL_WORD:          # user typed cancel
            return None                          # None means "cancel"
        try:                                     # try to run the next line; handle the error if it fails
            n = int(text)                        # convert text to a number; fails for "abc"
        except ValueError:                       # int() raises ValueError for bad text
            print("Invalid input: please enter a whole number (digits only)")   # explain the mistake
            continue                             # skip the rest and ask again
        if low <= n <= high:                     # chained comparison (Unit 4.2)
            return n                             # number is in range: give it back
        print(f"Invalid input: the number must be between {low} and {high}")   # number is out of range


def read_text(prompt):                           # prompt = the question shown to the user
    """Keep asking until the user enters a non-empty string."""
    while True:                                  # repeat until we return a valid text
        text = input(prompt).strip()             # read the text and remove outer spaces
        if text.lower() == CANCEL_WORD:          # user typed cancel
            return None                          # None means "cancel"
        if text:                                 # an empty string is falsy, so this is True only if text has something
            return text                          # valid: give the text back
        print("Invalid input: this cannot be empty")   # user pressed Enter without typing


# ===============================================================
# PART 2B: PRINTING HELPERS
# The column widths grow to fit the longest value, so full titles
# and names are always visible and the table stays aligned.
# ===============================================================
def print_books(pairs):                          # pairs = list of (book_id, details) to show
    """pairs is a list of (book_id, info) tuples."""
    # Width of each column = longest value in that column + 2 spaces.
    # max(len("ID"), ...) makes sure the heading itself also fits.
    # 'for b, _ in pairs' takes the book ID (b) and ignores the details (_).
    id_w = max(len("ID"), max(len(b) for b, _ in pairs)) + 2
    # here we take the title from each book's details
    title_w = max(len("Title"), max(len(i["title"]) for _, i in pairs)) + 2
    # and here the author
    author_w = max(len("Author"), max(len(i["author"]) for _, i in pairs)) + 2

    # {'ID':<{id_w}} means: print 'ID' left-aligned (<) in id_w characters.
    # {'Total':>6} means: right-aligned (>) in 6 characters.
    # The heading is printed on 2 lines of code, but it is one print().
    print(f"{'ID':<{id_w}}{'Title':<{title_w}}{'Author':<{author_w}}"
          f"{'Total':>6}{'Available':>10}")
    # "-" * 10 repeats the dash 10 times; 16 = 6 + 10 (the two number columns)
    print("-" * (id_w + title_w + author_w + 16))      # line under the heading

    for book_id, info in pairs:                        # one row per book
        # info is the details dictionary, so info['title'] is the title.
        # One row is printed on 3 lines of code, but it is one print().
        print(f"{book_id:<{id_w}}{info['title']:<{title_w}}"
              f"{info['author']:<{author_w}}"
              f"{info['total']:>6}{info['available']:>10}")


def print_issued(records):                       # records = list of issue records to show
    """Print a table of issue records (used by option 9 and by return)."""
    # Same idea as print_books: column width = longest value + 2.
    id_w = max(len("Book ID"), max(len(r["book_id"]) for r in records)) + 2
    # a record has only the book ID, so we look up the title in 'books'
    # (this statement is written on 2 lines)
    title_w = max(len("Title"),
                  max(len(books[r["book_id"]]["title"]) for r in records)) + 2
    name_w = max(len("Student"), max(len(r["name"]) for r in records)) + 2    # width of the name column
    roll_w = max(len("Roll"), max(len(r["roll"]) for r in records)) + 2       # width of the roll column
    # heading line (one print() written on 2 lines)
    print(f"{'Book ID':<{id_w}}{'Title':<{title_w}}"
          f"{'Student':<{name_w}}{'Roll':<{roll_w}}")
    print("-" * (id_w + title_w + name_w + roll_w))     # line under the heading
    for record in records:                             # one row per issue record
        # The issue record stores only the book ID, so we look up the title.
        title = books[record["book_id"]]["title"]
        # one row (one print() written on 2 lines)
        print(f"{record['book_id']:<{id_w}}{title:<{title_w}}"
              f"{record['name']:<{name_w}}{record['roll']:<{roll_w}}")


# ===============================================================
# PART 2C: ONE FUNCTION FOR EACH MENU OPTION
# ===============================================================

# ---------------------------------------------------------------
# 1. ADD A BOOK
# ---------------------------------------------------------------
def add_book():
    while True:                                  # keep asking until we get a new ID
        book_id = read_id("Enter book ID: ")     # ask for the ID
        if book_id is None:                      # user typed 'cancel'
            print("Cancelled.")                  # tell the user
            return                               # leave the function, back to the menu
        if book_id not in books:                 # 'in' checks dictionary keys; this ID is new
            break                                # good ID: leave the loop and continue
        # the ID is already used, so show a message (one print() on 2 lines); the loop asks again
        print("A book with this ID already exists. "
              "Try another ID, or type 'cancel' to go back.")
    title = read_text("Enter title: ")           # ask for the title
    if title is None:                            # user typed 'cancel'
        print("Cancelled.")                      # tell the user
        return                                   # back to the menu
    author = read_text("Enter author: ")         # ask for the author
    if author is None:                           # user typed 'cancel'
        print("Cancelled.")                      # tell the user
        return                                   # back to the menu
    copies = read_int("Enter number of copies: ", 1, 1000)   # a number from 1 to 1000
    if copies is None:                           # user typed 'cancel'
        print("Cancelled.")                      # tell the user
        return                                   # back to the menu
    # title() makes every word start with a capital letter,
    # so "clean code" is stored as "Clean Code".
    # A new book starts with all copies available (total = available = copies).
    # This statement creates a new key in the 'books' dictionary (written on 2 lines).
    books[book_id] = {"title": title.title(), "author": author.title(),
                      "total": copies, "available": copies}
    print("Book added successfully.")            # confirm to the user


# ---------------------------------------------------------------
# 2. DISPLAY ALL BOOKS
# ---------------------------------------------------------------
def display_books():
    if not books:                                # empty dictionary is falsy
        print("No books in the library.")        # nothing to show
        return                                   # back to the menu
    # books.items() gives (key, value) pairs; list() turns them into a list
    print_books(list(books.items()))


# ---------------------------------------------------------------
# 3 and 7. SEARCH
# Both options use this one function. The user can search again and
# again. If nothing matches, the user is asked again. If the user presses
# Enter without typing anything, the user is asked again too. The function
# ends only when the user types 'cancel'.
# 'only_author' is False for option 3 and True for option 7.
# ---------------------------------------------------------------
def search_and_show(prompt, only_author):
    if not books:                                # nothing to search in
        print("No books in the library.")        # tell the user
        return                                   # back to the menu
    print("(Search as many times as you like. Type 'cancel' to go back to the menu.)")   # a hint
    while True:                                  # repeat until the user types 'cancel'
        # read_text() asks again if the user presses Enter without typing (empty input),
        # and returns None only when the user types 'cancel'
        keyword = read_text(prompt)              # ask what to search for
        if keyword is None:                      # user typed 'cancel': stop
            print("Back to the menu.")           # tell the user
            return                               # leave the function, back to the menu
        keyword = keyword.lower()                # make the search case-insensitive
        matches = []                             # empty list; matching books go here
        for book_id, info in books.items():      # check every book one by one
            if only_author:                      # option 7
                # option 7: look only in the author name
                # 'keyword in text' is True if the keyword is a part of the text
                found = keyword in info["author"].lower()
            else:                                # option 3
                # option 3: look in the ID, the title and the author
                # ('or' means: True if any one of the three checks is True)
                found = (keyword in book_id.lower()
                         or keyword in info["title"].lower()
                         or keyword in info["author"].lower())
            if found:                            # this book matches
                matches.append((book_id, info))  # keep this book in the result list
        if matches:                              # a non-empty list is True
            print_books(matches)                 # show the result table
        else:                                    # the list is empty
            print("No matching book found.")     # nothing matched
        print()                                  # empty line, then the loop asks again


def search_book():                               # menu option 3
    # option 3: search in ID, title and author
    search_and_show("Enter book ID, title or author (or part of it): ", False)


# ---------------------------------------------------------------
# 4. ISSUE BOOKS (one or many books for the same student)
# ---------------------------------------------------------------
def issue_one(book_id, name, roll):              # handles ONE book ID for one student
    """Try to issue one book. Returns True if it was issued.
    Every message except 'Book not found' / 'Invalid ID' also shows the
    available copies (a book that does not exist has no copies)."""
    if not book_id.isalnum():                    # symbols like @ or - are not allowed
        print(f"  {book_id}: Invalid ID (use only letters and digits).")   # show the problem
        return False                             # False = nothing was issued
    if book_id not in books:                     # wrong ID: message, no crash
        print(f"  {book_id}: Book not found.")   # no copies are shown, the book does not exist
        return False                             # nothing was issued
    # Do not let the same student issue the same book twice.
    # We look through the issue records for the same book AND the same roll.
    for record in issued:                        # check every issue record
        if record["book_id"] == book_id and record["roll"] == roll:   # same book, same student
            # message (one print() on 2 lines)
            print(f"  {book_id}: This student has already issued this book. "
                  f"Available copies: {books[book_id]['available']}")
            return False                         # nothing was issued
    if books[book_id]["available"] == 0:         # no copy on the shelf
        # message (one print() on 2 lines)
        print(f"  {book_id}: Sorry, all copies are issued. "
              f"Available copies: {books[book_id]['available']}")
        return False                             # nothing was issued
    # All checks passed, so we can issue the book.
    books[book_id]["available"] -= 1             # one copy leaves the shelf
    # add one issue record to the list
    issued.append({"book_id": book_id, "name": name, "roll": roll})
    # success message (one print() on 2 lines)
    print(f"  {book_id}: '{books[book_id]['title']}' issued to {name} "
          f"(roll {roll}). Available copies: {books[book_id]['available']}")
    return True                                  # tell the caller it worked


def issue_book():                                # menu option 4
    # Student details are asked only once, then many books can be issued.
    name = read_text("Enter student name: ")     # ask for the student's name
    if name is None:                             # user typed 'cancel'
        print("Cancelled.")                      # tell the user
        return                                   # back to the menu
    name = name.title()                          # "asha das" becomes "Asha Das"
    roll = read_id("Enter student roll number: ")   # ask for the roll number
    if roll is None:                             # user typed 'cancel'
        print("Cancelled.")                      # tell the user
        return                                   # back to the menu
    # a hint (one print() written on 2 lines)
    print("Type one or more book IDs, e.g.  B101 B102, then press Enter. "
          "Type 'cancel' when you are done.")
    # After the IDs are typed and Enter is pressed, the books are issued and
    # the program asks for more IDs. We go back to the menu only when the
    # user types 'cancel'. Pressing Enter on an empty prompt asks again.
    count = 0                                    # how many books were issued in total
    while True:                                  # repeat until the user types 'cancel'
        # read_id_list() asks again if the user presses Enter without typing an ID
        ids = read_id_list("Book ID(s) to issue: ")   # a list like ["B101", "B102"]
        if ids is None:                          # user typed 'cancel': stop
            break                                # leave the while loop
        for book_id in ids:                      # handle each ID one by one
            if issue_one(book_id, name, roll):   # True means the book was issued
                count += 1                       # add 1 to the counter
    # After the loop: tell the user what happened.
    if count > 0:                                # at least one book was issued
        print(f"Done. {count} book(s) issued to {name}.")   # final summary
    else:                                        # the user cancelled without issuing anything
        print("Cancelled. No book was issued.")  # nothing changed


# ---------------------------------------------------------------
# 5. RETURN BOOKS (one or many books of the same student)
# ---------------------------------------------------------------
def return_one(book_id, roll):                   # handles ONE book ID for one student
    """Try to take back one book. Returns True if it was returned.
    Every message except 'Book not found' / 'Invalid ID' also shows the
    available copies (a book that does not exist has no copies)."""
    if not book_id.isalnum():                    # symbols like @ or - are not allowed
        print(f"  {book_id}: Invalid ID (use only letters and digits).")   # show the problem
        return False                             # False = nothing was returned
    if book_id not in books:                     # no such book in the library
        print(f"  {book_id}: Book not found.")   # no copies are shown, the book does not exist
        return False                             # nothing was returned
    # Look for the issue record of this book and this student.
    found = None                                 # None means "not found yet"
    for record in issued:                        # check every issue record
        if record["book_id"] == book_id and record["roll"] == roll:   # same book, same student
            found = record                       # remember the matching record
            break                                # stop searching once found
    if found is None:                            # this student never issued it
        # message (one print() on 2 lines)
        print(f"  {book_id}: This book is not issued to this student. "
              f"Available copies: {books[book_id]['available']}")
        return False                             # nothing was returned
    issued.remove(found)                         # remove the record from the list
    # Safety check: available copies can never be more than total copies.
    if books[book_id]["available"] < books[book_id]["total"]:   # there is still room on the shelf
        books[book_id]["available"] += 1         # one copy comes back to the shelf
    print(f"  {book_id}: returned. Available copies: {books[book_id]['available']}")   # success message
    return True                                  # tell the caller it worked


def return_book():                               # menu option 5
    while True:                                  # keep asking until we get a roll that has books
        roll = read_id("Enter student roll number: ")   # ask for the roll number
        if roll is None:                         # user typed cancel
            print("Cancelled.")                  # tell the user
            return                               # back to the menu
        # List comprehension: all records that belong to this student.
        # It is a short way of writing a for loop with an if inside a list.
        mine = [r for r in issued if r["roll"] == roll]
        if mine:                                 # a non-empty list: this student has books
            break                                # good roll: leave the loop and continue
        # this roll has no books; show a message (one print() on 2 lines); the loop asks again
        print("No books are currently issued to this roll number. "
              "Try again, or type 'cancel' to go back.")
    # We go back to the menu in only two cases:
    #   1. all books of this student have been returned, or
    #   2. the user typed 'cancel'.
    # Until then, we keep asking for more book IDs.
    count = 0                                    # how many books were returned
    while True:                                  # repeat until one of the two cases happens
        print("Books currently issued to this student:")   # heading for the table
        print_issued(mine)                       # show what the student still has
        # a hint (one print() written on 2 lines)
        print("Type one or more book IDs to return, e.g.  B101 B102, then press Enter "
              "(type 'cancel' to go back to the menu)")
        ids = read_id_list("Book ID(s) to return: ")   # a list like ["B101", "B102"]
        if ids is None:                          # user typed 'cancel': stop
            break                                # leave the while loop
        for book_id in ids:                      # handle each ID one by one
            if return_one(book_id, roll):        # True means the book was returned
                count += 1                       # add 1 to the counter
        mine = [r for r in issued if r["roll"] == roll]   # refresh the list
        if not mine:                             # nothing left to return
            print("All books of this student have been returned.")   # tell the user
            break                                # leave the while loop
    if count > 0:                                # at least one book was returned
        print(f"Done. {count} book(s) returned.")   # final summary
    else:                                        # the user cancelled without returning anything
        print("Cancelled. No book was returned.")   # nothing changed


# ---------------------------------------------------------------
# 6. BOOKS THAT ARE CURRENTLY UNAVAILABLE
# ---------------------------------------------------------------
def unavailable_books():
    # Keep only the books with zero copies on the shelf.
    # (a list comprehension written on 2 lines)
    unavailable = [(book_id, info) for book_id, info in books.items()
                   if info["available"] == 0]
    if not unavailable:                          # empty list: every book has a free copy
        print("All books are available.")        # tell the user
        return                                   # back to the menu
    print_books(unavailable)                     # show only the unavailable books


# ---------------------------------------------------------------
# 7. SEARCH BOOKS BY AUTHOR
# ---------------------------------------------------------------
def search_by_author():
    # Unlike option 3, this looks only in the author field,
    # so the result is more exact.
    search_and_show("Enter author name: ", True)


# ---------------------------------------------------------------
# 8. TOTAL NUMBER OF BOOKS AND AVAILABLE COPIES
# ---------------------------------------------------------------
def show_totals():
    # sum() with a generator adds up one value from every book.
    # books.values() gives only the details dictionaries (no IDs).
    total_copies = sum(info["total"] for info in books.values())         # all copies the library owns
    available = sum(info["available"] for info in books.values())        # copies on the shelf now
    print(f"Different books (titles): {len(books)}")   # len() = number of keys
    print(f"Total copies            : {total_copies}")   # show the total
    print(f"Available copies        : {available}")      # show the available copies
    # Issued copies = all copies minus the ones on the shelf.
    print(f"Copies currently issued : {total_copies - available}")


# ---------------------------------------------------------------
# 9. LIST OF CURRENTLY ISSUED BOOKS
# ---------------------------------------------------------------
def show_issued():
    if not issued:                               # empty list: nothing issued
        print("No books are currently issued.")   # tell the user
        return                                   # back to the menu
    print_issued(issued)                         # show the table of all issue records


# ===============================================================
# PART 3: MAIN MENU
# ===============================================================
# A triple-quoted string can span many lines. We print it every time.
MENU = """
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
(Tip: type 'cancel' at any prompt to go back to this menu)"""


def main():                                      # the program starts here (called at the bottom)
    while True:                                  # keep showing the menu until Exit
        print(MENU)                              # show the menu
        choice = input("Enter choice: ").strip() # read the user's choice as text
        # Call the function that matches the user's choice.
        # We compare with text ("1") because input() always gives text.
        if choice == "1":                        # user chose 1
            add_book()                           # run the add-book function
        elif choice == "2":                      # user chose 2
            display_books()                      # show all books
        elif choice == "3":                      # user chose 3
            search_book()                        # search by ID, title or author
        elif choice == "4":                      # user chose 4
            issue_book()                         # issue books
        elif choice == "5":                      # user chose 5
            return_book()                        # return books
        elif choice == "6":                      # user chose 6
            unavailable_books()                  # show unavailable books
        elif choice == "7":                      # user chose 7
            search_by_author()                   # search by author only
        elif choice == "8":                      # user chose 8
            show_totals()                        # show totals
        elif choice == "9":                      # user chose 9
            show_issued()                        # show issued books
        elif choice == "0":                      # user chose 0
            print("Exiting Library Book Management System. Goodbye!")         # farewell message
            break                                # leave the while loop, program ends
        else:                                    # anything else is not in the menu
            print("Invalid choice, please enter a number from the menu.")   # ask again


# This block runs only when the file is executed directly (Unit 13.2).
# If the user presses Ctrl+C (or the input ends), try/except shows a short
# message instead of a long error.
if __name__ == "__main__":
    try:                                         # run the program inside try
        main()                                   # start the program
    except (KeyboardInterrupt, EOFError):        # Ctrl+C, or no more input
        print("\nProgram stopped.")              # short message instead of a long error
