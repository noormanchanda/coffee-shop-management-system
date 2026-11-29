import users
import customers
import items
import bill_master
def ShowMenuOptions(choice):
     if(choice=="MainMenu"):
          print("""
+-------------------------------------------MAIN MENU------------------------------------------------+
|                                                                                                    |
|                                        1. MANAGE USERS                                             |
|                                        2. MANAGE CUSTOMERS                                         |
|                                        3. MANAGE ITEMS                                             |
|                                        4. MANAGE BILLS                                             |
|                                        5. MANAGE BILLS DETAILS                                     |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
""")
          ch=int(input("Enter your choice:"))
          if(ch==1):
               ShowMenuOptions("Users")
          elif(ch==2):
               ShowMenuOptions("customers")
          elif(ch==3):
               ShowMenuOptions("items")
          elif(ch==4):
               ShowMenuOptions("bills")
          elif(ch==5):
               ShowMenuOptions("bill_details")
               
     elif(choice=="Users"):
          print("""
+------------------------------------------MANAGE USER-----------------------------------------------+
|                                        1. ADD USER                                                 |
|                                        2. DELETE USER                                              |
|                                        3. UPDATE USER                                              |
|                                        4. DISPLAY USERS                                            |
|                                        5. MAIN MENU                                                |
+----------------------------------------------------------------------------------------------------+
""")
          ch=int(input("Enter your choice:"))
          if(ch==1):
               full_name=input("Enter your Full name:  ")
               user_name=input("Enter your Username:  ")
               password=input("Enter your Password:  ")
               users.insert(full_name,user_name,password)
               ShowMenuOptions("Users")

          elif(ch==2):
               customers.search()
               user_id=input("Enter User ID to Delete:  ")
               users.delete(user_id)
               ShowMenuOptions("Users")
          elif(ch==3):
               user_id=input("Enter your User ID:  ")
               nfull_name=input("Enter your New Full Name:  ")
               npassword=input("Enter your New Password:  ")
               users.update(user_id,npassword,nfull_name)
               ShowMenuOptions("Users")
               
          elif(ch==4):
               users.getall()
               ShowMenuOptions("Users")
               
          elif(ch==5):
               ShowMenuOptions("MainMenu")



     elif(choice=="customers"):
          print("""
+------------------------------------------MANAGE CUSTOMERS------------------------------------------+
|                                        1. ADD CUSTOMER                                             |
|                                        2. DELETE CUSTOMER                                          |
|                                        3. UPDATE CUSTOMER                                          |
|                                        4. DISPLAY CUSTOMERS                                        |
|                                        5. MAIN MENU                                                |
+----------------------------------------------------------------------------------------------------+
""")
          ch=int(input("Enter your choice:"))
          if(ch==1):
               customer_name=input("Enter your Name:  ")
               address=input("Enter your Address:  ")
               phone_no=input("Enter your Phone Number:  ")
               customers.insert(customer_name,address,phone_no)
               ShowMenuOptions("customers")

          elif(ch==2):
               customers.search()
               customer_id=input("Enter User ID to Delete:  ")
               customers.delete(customer_id)
               ShowMenuOptions("customers")
          elif(ch==3):
               customer_id=input("Enter your User ID:  ")
               n_name=input("Enter your New Name:  ")
               n_address=input("Enter your Address:  ")
               n_phone_no=input("Enter your New Phone Number:  ")
               customers.update(customer_id,n_name,n_address,n_phone_no)
               ShowMenuOptions("customers")
               
          elif(ch==4):
               customers.getall()
               ShowMenuOptions("customers")
               
          elif(ch==5):
               ShowMenuOptions("MainMenu")




     elif(choice=="items"):
          print("""
+------------------------------------------MANAGE ITEMS------------------------------------------+
|                                        1. ADD ITEM                                             |
|                                        2. DELETE ITEM                                          |
|                                        3. UPDATE ITEM                                          |
|                                        4. DISPLAY ITEMS                                        |
|                                        5. MAIN MENU                                            |
+------------------------------------------------------------------------------------------------+
""")
          ch=int(input("Enter your choice:"))
          if(ch==1):
               item_name=input("Enter Item Name:  ")
               mrp=input("Enter Item MRP:  ")
               items.insert(item_name,mrp)
               ShowMenuOptions("items")

          elif(ch==2):
               items.search()
               item_id=input("Enter Item ID to Delete:  ")
               items.delete(item_id)
               ShowMenuOptions("items")
          elif(ch==3):
               item_id=input("Enter Item  ID:  ")
               n_name=input("Enter Item New Name:  ")
               n_mrp=input("Enter Item New MRP:  ")
               items.update(items_id,n_name,n_mrp)
               ShowMenuOptions("items")
               
          elif(ch==4):
               items.getall()
               ShowMenuOptions("items")
               
          elif(ch==5):
               ShowMenuOptions("MainMenu")









ShowMenuOptions("MainMenu")
 
