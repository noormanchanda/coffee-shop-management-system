import users
import init_menu
print("-------------------LOGIN PANEL----------------")
while True:
     user_name=input("Enter User Name: ")
     password=input("Enter Password: ")
     x=users.login(user_name,password)
     if x==True:
          init_menu.ShowMenuOptions("MainMenu")
     else:
          print("Invalid UserName/Password. Please Try Again!!!")
