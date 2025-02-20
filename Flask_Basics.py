from flask import Flask,render_template,request,redirect,url_for
import pymysql
import pymysql.cursors

app = Flask(__name__)

connection = pymysql.connect(host="localhost",user="root",password="2005",database="data_database",cursorclass=pymysql.cursors.DictCursor)
cursor = connection.cursor()

@app.route('/home')
def home():
    query = "SELECT * FROM crud"
    cursor.execute(query)
    data = cursor.fetchall()
    print(data)    
    return render_template('home.html',datas=data)

@app.route('/add_data',methods=['GET','POST'])
def add():
    return render_template('add.html')

@app.route('/add',methods=['GET','POST'])
def add_data():
    Name = request.form['name']
    Roll = request.form['rollno']
    Age = request.form['age']
    
    query = "INSERT INTO crud (Name, RollNo, Age) VALUES (%s, %s, %s)"
    values = (Name, Roll, Age)
    cursor.execute(query, values)
    connection.commit()
    print("Data Inserted Successfully")
    
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)