from flask import Flask, jsonify, request
import pymysql
import pymysql.cursors

app = Flask(__name__)

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Zuva@2007",
        database="crud_database",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/add", methods=["POST"])
def add_users():
    data = request.json
    connection = get_connection()
    cursor = connection.cursor()
    sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
    cursor.execute(sql, (data["name"], data["email"]))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message": "user added successfully"})

@app.route("/users", methods=["GET"])
def get_users():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return jsonify(users)

@app.route("/update/<int:id>", methods=["PUT"])
def update_user(id):
    data = request.json
    connection = get_connection()
    cursor = connection.cursor()
    sql = "UPDATE users SET name=%s, email=%s WHERE id=%s"
    cursor.execute(sql, (data["name"], data["email"], id))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message": "updated successfully"})

@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_user(id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE id=%s", (id,))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message": "deleted successfully"})

if __name__ == "__main__":
    app.run(debug=True)
