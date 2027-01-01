import csv
def addBook():
    fout=open("book.csv",'a',newline='')
    writerobj=csv.writer(fout)
    ch='y'
    while ch=='y':
        id=input("Enter book id:")
        title=input("Enter title:")
        author=input("Enter author:")
        publisher=input("Enter publisher:")
        genre=input("Enter genre:")
        price=float(input("Enter price:"))
        quantity=int(input("Enter quantity:"))
        availability=input("Enter whether it is available or not ?")
        book=[id,title,author,publisher,genre,price,quantity,availability]
        writerobj.writerow(book)
        ch=input("Do you want to continue?")
    fout.close()
def displayBook():
    fin=open("book.csv",'r',newline='')
    readerobj=csv.reader(fin)
    for book in readerobj:
        print(book)
    fin.close()
def searchBook():
    fin=open("book.csv",'r',newline='')
    book_id=input("Enter book id to search book:")
    readerobj=csv.reader(fin)
    found=False
    for book in readerobj:
        if book_id==book[0]:
            print(book)
            print("Book successfully found.")
            found=True
    if found==False:
        print("Book not found.")
    fin.close()
def updateBook():
    fin=open("book.csv",'r',newline='')
    readerobj=csv.reader(fin)
    books=list(readerobj)
    fin.close()
    book_id=input("Enter book id to be updated:")
    found=False
    for book in books:
        if book[0]==book_id:
            found=True
            book[1]=input("Enter new title:")
            book[2]=input("Enter new author:")
            book[3]=input("Enter new publisher:")
            book[4]=input("Enter new genre:")
            book[5]=float(input("Enter new price:"))
            book[6]=int(input("Enter new quantity:"))
            book[7]=input("Enter whether it is available or not ?")
    if found==False:
        print("Book not found.")
    fout=open("book.csv","w",newline='')
    writerobj=csv.writer(fout)
    writerobj.writerows(books)
    print("Book successfully updated")
    fout.close()
def deleteBook():
    import os
    import csv
    fin=open("book.csv",'r',newline='')
    fout=open("temp.csv",'w',newline='')
    writerobj=csv.writer(fout)
    readerobj=csv.reader(fin)
    found=False
    book_id=input("Enter book id to be deleted:")
    for book in readerobj:
        if book[0]==book_id:
            found=True
        else:
            writerobj.writerow(book)
    if found:
        print("Book successfully found and deleted.")
    else:
        print("Book not found.")
    fin.close()
    fout.close()
    os.remove("book.csv")
    os.rename("temp.csv","book.csv")