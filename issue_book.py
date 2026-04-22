from utils import issue_books, books

def issue_book() :
    issue = input("Enter the Book you want: ")
    if issue in books :
        books.remove(issue)
        issue_books.append(issue)
        print("Congratulations!!✨Book has been Issued!!")
    else:
        print("OOPS!!😕 Book not Available!!")

