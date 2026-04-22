from utils import books
def show():
    if len(books)==0:
        print("OOPS!! No book is available")
    else :
        for x in books :
            print(x)
