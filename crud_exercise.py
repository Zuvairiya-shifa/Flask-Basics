from flask import Flask,jsonify,request,render_template,redirect,url_for
import pymysql
import pymysql.cursors

app=Flask(__name__)

#DATABSE CONNECTION:
connection=pymysql.connect(host="localhost",
                           user="root",
                           password="Zuva@2007",
                           database="crud_database",
                           cursorclass=pymysql.cursors.DictCursor)
cursor=connection.cursor()

@app.route("/add",methods=["POST"])
def add_users():
    data=request.json
    sql="INSERT INTO users(name,email) values(%s,%s)"
    cursor.execute(sql,(data["name"],data["email"]))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message":"users added successfully"})

@app.route("/users",methods=["GET"])
def get_users():
    cursor.execute("SELECT * FROM users")
    users=cursor.fetchall()
    cursor.close()
    connection.close()
    return jsonify(users)

@app.route("/update/<int:id>",methods=["PUT"])
def update_user(id):
    data = request.json
    sql="UPDATE users SET name=%s,email=%s WHERE id=%s"
    cursor.execute(sql,(data["name"],data["email"],id))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message":"updated successfully"})

@app.route("/delete/<int:id>",methods=["DELETE"])
def delete_user(id):
    cursor.execute("DELETE FROM users WHERE id=%s", (id))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message":"Deleted successfully"})


if __name__ == '__main__':
    app.run(debug=True)