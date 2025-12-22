from flask import Flask,jsonify,request,render_template

app = Flask(__name__)

@app.route("/login",methods=['GET'])
def login():
    return jsonify({"name":"shifa"})

@app.route("/add",methods=['POST'])
def add():
    data = request.get_json()
    op1 = data['operand1']
    op2 = data['operand2']
    return jsonify({"Response":op1+op2})

    return 
if __name__ == "__main__":
    app.run(debug=True)

