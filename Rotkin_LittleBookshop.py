'''Pseudo Code:
    overall program:

            def main():
                controls the 3 lists
                controls the main menu and the conditions that make each opption run.

                show_books(books)
                    shows the books that are currently in the book list using a for loop
                    uses an acumulator to count the number of books
                    gives helpful message if there is nothing in the book list
                    prints total titles, using len(books)

                add_books(books)
                    asks the customer which title he wants to add to the inventory
                    while the title is an invalid "" the program loops until they enter a valid title
                    if the title is not in the book list the title is appended to the list
                    otherwise the customer is told that the book is already in the inventory.

                search_books(books)
                    asks the customer for a book they would like to search for
                    again the while loop for the invalid space entry
                    if the book is not in book list a helpful message is printed
                    and returns False
                    if book is in list customer is told
                    and returns True

                add_to_basket(books,basket)
                    asks customer to enter title to add to basket
                    while loop again
                    if the book is in the book list then it is added to the basket list
                    otherwise prints book is not available to add to basket

                remove_from_basket(basket)
                    asks user for book they would like to remove from the basket
                    while loop
                    if book is not in basket then told book is not in basket
                    otherwise book is removed from basket

                show_basket(basket)
                    uses an acumulator and a for loop to loop through and show what is in the basket
                    if len(basket) == 0 than message is printed

                complete_purchase(basket,sales_history)
                    if there are no books in basket (using len) then prints helpful message
                    otherwise loops through basket using for loop and appends each item to sales_history list
                    prints books being printed and total books purchased
                    uses while loop and .pop() to empty basket list

                show_sales_report(sales_history)
                    if len(sales_history) == 0 prints no books purchased
                    otherwise prints total sales and titles purchased using a for loop
                    then asks user for a title they would like to look up purchases for
                    using a for loop we loop through sales_history to see how many (if any) of our books == the title we're
                    searching, using an acumulator
                    prints how many copies of that book were sold

                start_new_cutomer(basket)
                    if basket is empty prints store is ready for a new customer
                    otherwise asks user if he would like to empty the basket
                    uses while loop to keep prompting the user untill he answers with a valid "yes" or "no"
                    if yes then uses a while loop and .pop() to empty the list
                    if no prints basket is preserved

List of Functions:

    def show_books(books):

    def add_book(books):

    def search_book(books):
        returns True or False

    def add_to_basket(books, basket):

    def remove_from_basket(basket):

    def show_basket(basket):

    def complete_purchase(basket, sales_history):

    def show_sales_report(sales_history):

    def start_new_customer(basket):

    def main():

                    '''

def show_books(books):
    acum = 0
    for book in books:
        acum += 1
        print(f"{acum}. {book}")
    if len(books) == 0:
        print("There are no books in stock, try again tomorrow!")

    print(f"Total Titles: {len(books)}")

def add_book(books):
    customer_add_book = input("Enter a book name you would like to add to the inventory: ").strip()
    # a while loop that I use many times to validate an input that is just spaces
    while customer_add_book == "":
        print("Please enter a valid book name")
        customer_add_book = input("Enter a book name you would like to add to the inventory: ").strip()
    if customer_add_book not in books:
        # appending the book to the book list
        books.append(customer_add_book)
        print(f"Added {customer_add_book} to the inventory")
    else:
        print(f"The book, {customer_add_book}, is already in the inventory")

def search_book(books):
    if_available = input("Enter a book name you would like to search: ").strip()
    while if_available == "":
        print("Please enter a valid book name")
        if_available = input("Enter a book name you would like to search: ")
    if if_available not in books:
        # using logic to check if the book is in the inventory
        print("Book is not available")
        return False
    else:
        print(f"The book, {if_available}, is available")
        return True

def add_to_basket(books, basket):
    book_to_add_to_basket = input("Enter a book name you would like to add to basket: ").strip()
    while  book_to_add_to_basket == "":
        print("Please enter a valid book name")
        book_to_add_to_basket = input("Enter a book name you would like to add to basket: ").strip()
    if book_to_add_to_basket in books:
        basket.append(book_to_add_to_basket)
        print(f"Added {book_to_add_to_basket} to the basket")
    else:
        print(f"The book, {book_to_add_to_basket}, is not available")

def remove_from_basket(basket):
    book_to_remove = input("Enter a book name you would like to remove: ")
    while book_to_remove == "":
        print("Please enter a valid book name")
        book_to_remove = input("Enter a book name you would like to remove: ")
    if book_to_remove not in basket:
        print(f"The book, {book_to_remove}, is not in your basket")
    else:
        #if book in basket then removing it using .remove()
        basket.remove(book_to_remove)
        print(f"Removed {book_to_remove} from the basket")


def show_basket(basket):
    acum = 0
    for book in basket:
        acum += 1
        print(f"{acum}. {book}")
        # using len to check if there are any books in the basket
    if len(basket) == 0:
        print("There are no books in your basket.")

    print(f"Total Titles: {len(basket)}")

def complete_purchase(basket, sales_history):
    if len(basket) == 0:
        print("There are no books in your basket, and so nothing to purchase.")
    else:
        # using for loop to append every book that is in the basket (being purchased) onto the sales_history list
        for book in basket:
            sales_history.append(book)
        print(f"Books being purchased: {basket}")
        print(f"Total Titles Purchased: {len(basket)}")
        while len(basket) > 0:
            basket.pop()
        print("Thank you for visiting The Little Bookshop!")

def show_sales_report(sales_history):
    if len(sales_history) == 0:
        print("No books were purchased.")
    else:
        print("Sales Report:")
        print(f"Total Sales: {len(sales_history)}")
        print("Titles Sold:")
        acum = 0
        for book in sales_history:
            acum += 1
            print(f"{acum}. {book}")

        title_chosen = input("Enter book name you would like to see sales count of: ")
        acumu = 0
        # for loop looping through sales_history to see if the title is the book we are trying to check the sales of
        for book in sales_history:
            if book == title_chosen:
                acumu += 1
        print(f"{acumu} copies of {title_chosen} were sold. ")


def start_new_customer(basket):
    if basket == []:
        print("The shop is ready for a new customer.")
    elif basket != []:
        discard_books = input("Do you want to discard books in basket (yes/no)? ").strip().lower()
        # while loop so if the user enters anything but'yes or 'no' he gets reprompted
        while discard_books != "yes" and discard_books != "no":
            print("You must enter yes or no.")
            discard_books = input("Do you want to discard books in basket (yes/no)? ").strip().lower()
        if discard_books == "yes":
            # while loop to empty the basktet loop
            while len(basket) > 0:
                basket.pop()
            print("Basket emptied.")
        else:
            print("Basket preserved.")



def main():
    books = ["Moonlight Tales", "Python Puzzles", "Garden Stories"]

    basket = []
    sales_history = []

    while True:
        # the menu
        print("====================================")
        print("      THE LITTLE BOOKSHOP           ")
        print("====================================")

        print("1. Display available books")
        print("2. Add a new title to the shop")
        print("3. Search for a book")
        print("4. Add a book to the basket")
        print("5. Remove a book from the basket")
        print("6. View the basket")
        print("7. Complete purchase")
        print("8. View sales report")
        print("9. Start a new customer")
        print("10. Exit")

        choice = input("Enter your choice (1-10): ").strip()

        if choice == "1":
            show_books(books)
        elif choice == "2":
            add_book(books)
        elif choice == "3":
            search_book(books)
        elif choice == "4":
            add_to_basket(books,basket)
        elif choice == "5":
            remove_from_basket(basket)
        elif choice == "6":
            show_basket(basket)
        elif choice == "7":
            complete_purchase(basket, sales_history)
        elif choice == "8":
            show_sales_report(sales_history)
        elif choice == "9":
            start_new_customer(basket)
        elif choice == "10":
            break

        else:
            print("Please enter a valid input")

# calling the entire program to start
if __name__ == "__main__":
    main()