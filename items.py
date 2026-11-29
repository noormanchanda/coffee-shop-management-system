import mysql.connector
import datetime
from tabulate import tabulate

def insert(item_name,mrp):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="insert into items(item_name,mrp)values('{0}','{1}')".format(item_name,mrp) 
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


 
def delete(item_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="delete from items where item_id={0}".format(item_id)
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

 


def getall():
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from items"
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

 

def getbyid(item_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from items where item_id={0}".format(item_id)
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
          query="select * from items"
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
          name=input("Enter Item Name: ")
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from items where item_name like '%"+name+"%'"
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

 
