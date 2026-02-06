import csv
import os
from datetime import datetime

FILE_NAME = "books.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["BookID", "Title", "Author", "Status", "IssuedTo", "IssuedDate"])

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Title: ")
    author = input("Enter Author: ")

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([book_id, title, author, "Available", "", ""])

    print("Book added successfully!")

def view_books():
    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)

def issue_book():
    book_id = input("Enter Book ID to issue: ")
    rows = []
    found = False

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows.append(header)

        for row in reader:
            if row[0] == book_id and row[3] == "Available":
                row[3] = "Issued"
                row[4] = input("Issued To: ")
                row[5] = datetime.now().strftime("%Y-%m-%d")
                found = True
            rows.append(row)

    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    if found:
        print("Book issued successfully!")
    else:
        print("Book not found or already issued.")

def return_book():
    book_id = input("Enter Book ID to return: ")
    rows = []
    found = False

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows.append(header)

        for row in reader:
            if row[0] == book_id and row[3] == "Issued":
                row[3] = "Available"
                row[4] = ""
                row[5] = ""
                found = True
            rows.append(row)

    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    if found:
        print("Book returned successfully!")
    else:
        print("Book not found or not issued.")

def menu():
    initialize_file()

    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            print("Thank you for using Library System!")
            break
        else:
            print("Invalid choice! Try again.")

menu()
