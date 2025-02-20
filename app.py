import pymysql
import pymysql.cursors

connection = pymysql.connect(host="localhost",user="root",password="2005",database="data_database",cursorclass=pymysql.cursors.DictCursor)
cursor = connection.cursor()

if cursor:
    print("connected")
else:
    print("Not connected")
    
Name = input("Enter Name: ")
Roll = input("Enter Roll: ")
Age = input("Enter Age: ")

query = "INSERT INTO crud (Name, RollNo, Age) VALUES (%s, %s, %s)"
values = (Name, Roll, Age)
cursor.execute(query, values)
connection.commit()
print("Data Inserted Successfully")

print("Added Data: ")
query = "SELECT * FROM crud"
cursor.execute(query)
data = cursor.fetchall()
print(data)