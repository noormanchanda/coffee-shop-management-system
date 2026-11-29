import mysql.connector
import datetime
from tabulate import tabulate

def insert(customer_id):
     try:
          billing_dt=datetime.datetime.now()
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="insert into bill_master(customer_id,billing_dt)values('{0}','{1}')".format(customer_id,billing_dt) 
          cur=con.cursor()
          cur.execute(query)
          con.commit()
          bill_id=str(cur.lastrowid)
          cur.close()
          if(con.is_connected()):
               con.close()
          return bill_id;
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")
               
def delete_bill_details(bill_master_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="delete from bill_details where bill_master_id={0}".format(bill_master_id)
          cur=con.cursor()
          cur.execute(query)
          con.commit()
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")
 

def delete_bill(bill_master_id):
     try:
          delete_bill_details(bill_master_id)
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="delete from bill_master where bill_master_id={0}".format(bill_master_id)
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


 
def get_bill_details(bill_master_id):
     try:
          
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select b.bill_detail_id,i.item_id,i.item_name,b.qty,b.price,(b.price *b.qty) as total  from bill_details b inner join items i on b.item_id=i.item_id where b.bill_master_id={0}".format(bill_master_id)
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          headers = [i[0] for i in cur.description]
          print(tabulate(records, headers=headers, tablefmt="grid"))
          total=0
          for row in records:
               total=total+ row[3]*row[4]
          print("Total Bill Amount: ",total)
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
          query="select bill_master_id,c.customer_id,customer_name,billing_dt from bill_master a inner join customers c on c.customer_id=a.customer_id"
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          for row in records:
               print("Bill Id: ",row[0], "\tCustomer: ", row[2], "\tBill Date: ", row[3])
               get_bill_details(row[0])
               print()
               print("------------------------------------------------------------------")
               print()

               
          cur.close()
          if(con.is_connected()):
               con.close()
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")

 
 
def search_by_customer(customer_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select bill_master_id,c.customer_id,customer_name,billing_dt from bill_master a inner join customers c on c.customer_id=a.customer_id where a.customer_id ={0}".format(customer_id)
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          for row in records:
               print("Bill Id: ",row[0], "\tCustomer: ", row[2], "\tBill Date: ", row[3])
               get_bill_details(row[0])
               print()
               print("------------------------------------------------------------------")
               print()

          
          cur.close()
          if(con.is_connected()):
               con.close()
          
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")



def search_by_bill_master_id(bill_master_id):
     try:
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select bill_master_id,c.customer_id,customer_name,billing_dt from bill_master a inner join customers c on c.customer_id=a.customer_id where bill_master_id ={0}".format(bill_master_id)
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          for row in records:
               print("Bill Id: ",row[0], "\tCustomer: ", row[2], "\tBill Date: ", row[3])
               get_bill_details(row[0])
               print()
               print("------------------------------------------------------------------")
               print()

          
          cur.close()
          if(con.is_connected()):
               con.close()
          
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")

  


def search_by_dt():
     try:
          starting_dt=input("Enter Starting Date(yyyy-mm-dd): ")
          end_date=input("Enter Ending Date(yyyy-mm-dd): ")
          con=mysql.connector.connect(host="localhost",user="root",password="student",database="dbcoffeeshop")
          query="select * from bill_master where billing_dt between '{0}' and '{1}'".format(starting_dt,end_date)
          cur=con.cursor()
          cur.execute(query)
          records=cur.fetchall()
          for row in records:
               print("Bill Id: ",row[0], "\tCustomer: ", row[2], "\tBill Date: ", row[3])
               get_bill_details(row[0])
               print()
               print("------------------------------------------------------------------")
               print()

          cur.close()
          if(con.is_connected()):
               con.close()
          
     except Exception as e:
          with open("errorlog.txt","a") as obj:
               obj.write(str(e)+"-"+str(datetime.datetime.now())+"\n")
               print("Something went wrong. Please try again later")
