import sys
def init_phonebook():
    rows, cols=int(input("Please enter initial number of contacts: ")),int(input("Please enter initial number of contacts: "))
    phone_book = []
    print(phone_book)
    for i in range(rows):
       print("\nEnter contact %d details in the following order (only):" % (i+1))
       print("NOTE:* indicates mandatory field")
       print("...........................................................")
       temp = []
       for j in range(cols):
           if j == 0:
               temp.append(str(input("Enter Name*: ")))
               if temp[j] == '' or temp[j] == ' ':
                   sys.exit("Name is a mandatory field. Exiting due to blank field...")
                   if j == 1:
                       temp.append(int(input("Enter  Number*: ")))
               if j == 2:
                     temp.append(str(input("Enter Email ID: ")))
                     if temp[j] == '' or temp[j] == ' ':
                         temp[j] = None
               if j == 3:
                     temp.append(str(input("Enter date of birth(dd/mm/yy): "))) 
                     if temp[j] == '' or temp[j] == ' ':
                         temp[j] = None
               if j == 4:
                     temp.append(str(input("Enter Address: ")))
                     if temp[j] == '' or temp[j] == ' ':
                         temp[j] = None