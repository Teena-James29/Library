import sqlite3
conn = sqlite3.connect("library.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    available INTEGER
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS members (
    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
)
""")

def add_book():
    t = input("Book Title: ")
    a = input("Author: ")
    c.execute("INSERT INTO books (title, author, available) VALUES (?, ?, 1)", (t, a))
    conn.commit()
    print("Book Added!\n")

def add_member():
    n = input("Member Name: ")
    c.execute("INSERT INTO members (name) VALUES (?)", (n,))
    conn.commit()
    print("Member Added!\n")

def borrow_book():
    bid = input("Enter Book ID: ")
    c.execute("SELECT available FROM books WHERE book_id=?", (bid,))
    data = c.fetchone()

    if not data:
        print("Book not found!\n")
        return

    if data[0] == 0:
        print("Book already borrowed!\n")
        return

    c.execute("UPDATE books SET available=0 WHERE book_id=?", (bid,))
    conn.commit()
    print("Book Borrowed!\n")

def return_book():
    bid = input("Enter Book ID: ")
    c.execute("SELECT available FROM books WHERE book_id=?", (bid,))
    data = c.fetchone()

    if not data:
        print("Book not found!\n")
        return

    if data[0] == 1:
        print("Book is already available.\n")
        return

    c.execute("UPDATE books SET available=1 WHERE book_id=?", (bid,))
    conn.commit()
    print("Book Returned!\n")

def show_available():
    c.execute("SELECT * FROM books WHERE available=1")
    data = c.fetchall()
    print("\nAvailable Books:")
    for b in data:
        print(b)
    print()

def show_borrowed():
    c.execute("SELECT * FROM books WHERE available=0")
    data = c.fetchall()
    print("\nBorrowed Books:")
    for b in data:
        print(b)
    print()

while True:
    print("""
Library Menu
1. Add Book
2. Add Member
3. Borrow Book
4. Return Book
5. Show Available Books
6. Show Borrowed Books
7. Exit
""")

    ch = input("Enter choice: ")

    if ch == '1':
        add_book()
    elif ch == '2':
        add_member()
    elif ch == '3':
        borrow_book()
    elif ch == '4':
        return_book()
    elif ch == '5':
        show_available()
    elif ch == '6':
        show_borrowed()
    elif ch == '7':
        print("Exiting...")
        break
    else:
        print("Invalid choice!\n")

conn.close()
