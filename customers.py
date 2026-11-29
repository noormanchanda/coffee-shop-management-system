import mysql.connector
import datetime
from tabulate import tabulate

def insert(customer_name,address,phone_no):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="insert into customers(customer_name,address,phone_no)values('{0}','{1}','{2}')".format(customer_name,address,phone_no) 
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




 
def delete(customer_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="delete from customers where customer_id={0}".format(customer_id)
          cur=con.cursor()
          cur.execute(query)
          con.commit()
          print ("RECORD DELETED SUCCESSFULLY")
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")

 


def getbyid(customer_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from customers where customer_id={0}".format(customer_id)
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


 
def getall():
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from customers"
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



def update(customer_id,name,address,phone_no):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="update from customers set customer_name='{1}',address='{2}', phone_no='{3}' where customer_id='{0}'".format(customer_id,name,address,phone_no)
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








 

def search():
     try:
          name=input("Enter Search Name: ")
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from customers where customer_name like '%"+name+"%'"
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

