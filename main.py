from addbook import add
from issue_book import issue_book
from show_book import show
from return_book import returnn

def library():
    while True:
        print("1 >> To Add The Books")
        print("2 >> To Show The Books")
        print("3 >> To Issue The Books")
        print("4 >> To Return The Books")
        print("5 >> To Exitt")

        choice = int(input("enter your choice: "))

        if choice==1 :   add()
        elif choice==2: show()
        elif choice==3: issue_book()
        elif choice==4: returnn()
        elif choice==5: 
            print("Thank you, HAVE A NICE DAY!!")
            break
        else:
            print("Invalid Choice")
library()
