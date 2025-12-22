from flask import Flask, jsonify,request
app = Flask(__name__)

@app.route('/login/<username>',methods=['GET', 'POST'])
def home(username):
    if request.method == 'POST':
        data = request.get_json()
        user = data.get('user')
        password = data.get('pass')
        if user == 'admin' and password == 'secret':
            return jsonify({"message": "Login successful", "username": username}),200
        else:
            return jsonify({"message": "Invalid credentials"}),401
    else:
        print(f"Username: {username}")
        return jsonify({"message": "Login page", "username": username})
if __name__ == '__main__':
    app.run(debug=True)