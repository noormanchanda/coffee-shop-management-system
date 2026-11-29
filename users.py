import mysql.connector
import datetime
from tabulate import tabulate

def insert(user_name,full_name,password):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="insert into users(user_name,full_name,password)values('{0}','{1}','{2}')".format(user_name,full_name,password) 
          cur=con.cursor()
          cur.execute(query)
          con.commit()
          print ("RECORD INSERTED SUCCESSFULLY")
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")


 
def delete(user_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="delete from users where user_id={0}".format(user_id)
          cur=con.cursor()
          cur.execute(query)
          con.commit()
          x=cur.rowcount
          if x==1:
               print ("RECORD DELETED SUCCESSFULLY")
          else:
               print("NO RECORD DELETED")
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")




def getall():
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from users"
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          headers = [i[0] for i in cur.description]
          print(tabulate(records, headers=headers, tablefmt="grid"))
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")

 

def getbyid(user_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from users where user_id={0}".format(user_id)
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          headers = [i[0] for i in cur.description]
          print(tabulate(records, headers=headers, tablefmt="grid"))
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")



def login(user_name,password):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from users where user_name='{0}' and password='{1}'".format(user_name, password)
          cur=con.cursor()
          cur.execute(query)
          record=cur.fetchone()
          cur.close()
          if(con.is_connected()):
               con.close()
          
          if record!=None:
               return True

          else:
               return False
               
          
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")
    
          
def update(user_id,password,full_name):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="update from users set full_name='{0}',password='{1}' where user_id={2}".format(full_name,password,user_id)
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          if len(records)!=0:
               print("RECORD UPDATED SUCCESSFULLY")
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")


 
def getall():
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from users"
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          headers = [i[0] for i in cur.description]
          print(tabulate(records, headers=headers, tablefmt="grid"))
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")

 

def search():
     try:
          name=input("Enter Search Name: ")
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from users where full_name like '%"+name+"%'"
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          if(len(records)==0):
               print("No Record Found. Search Again!")
               search();
          headers = [i[0] for i in cur.description]
          print(tabulate(records, headers=headers, tablefmt="grid"))
          cur.close()
          if(con.is_connected()):
               con.close()
          
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")

