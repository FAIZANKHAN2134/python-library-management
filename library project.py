available_books = ["harry potter", "The Lord of the Rings", "War and Peace" , "The Great Gatsby" , "Crime and Punishment"]
borrowed_books = []
print("--------------welcome--------------")

print("1 → View available books")
print("2 → Add a book")
print("3 → Search for a book")
print("4 → Borrow a book")
print("5 → check borrowed books")
print("6 → Return a book")
print("7 → Exit")

while True:
  user = input("enter one option / type 8 for library menu again")
  if user == "1":
    print("----------available books-----------")
    for available_book in available_books:
     print(available_book)
  elif user == "8":
      print("1 → View available books")
      print("2 → Add a book")
      print("3 → Search for a book")
      print("4 → Borrow a book")
      print("5 → check borrowed books")
      print("6 → Return a book")
      print("7 → Exit")
  elif user == "7":
      break

  elif user == "2":
   add_book = input("enter the name of the book you want to add")
   if not add_book.strip():
      print(" enter a valid book name")
   else:
    for available_book in available_books:
     if add_book.strip().lower() == available_book.strip().lower():
        print("book already exists")
        break
    else:
     available_books.append(add_book)
     print(f"{add_book} was added successfully!")

  elif user == "3":
   book_found = False
   exists = input("enter a book name to see if it is present in the library")
   if not exists.strip():
       print("enter a valid book name")
   else:
    for available_book in available_books:
      if exists.strip().lower() == available_book.strip().lower():
           print(f"{exists} is present in the library!")
           book_found = True
    if not book_found:
       print("book not found")

  elif user == "4":
       book_borrowed = False
       user1 = input("enter the book name you want to borrow")
       for available_book in available_books:
           if user1.strip().lower() == available_book.strip().lower():
               available_books.remove(available_book)
               borrowed_books.append(available_book)
               book_borrowed = True
               print(f"{user1} successfully borrowed")
               break
       if book_borrowed == False:
              print("book not found ")

  elif user == "5":
      print(borrowed_books)

  elif user == "6":
      book_returned = False
      user2 = input("enter the book name you want to return")
      for borrowed_book in borrowed_books:
          if user2.strip().lower() == borrowed_book.strip().lower():
              borrowed_books.remove(borrowed_book)
              available_books.append(borrowed_book)
              book_returned = True
              print(f"{user2} successfully returned ")
              break
      if book_returned == False:
          print("book not found")



