from flask import Flask,jsonify,request,render_template
import pymysql

app = Flask(__name__)

Data = []

# {
#     "user":"zuva",
#     "pass":2007,
#     "city":"salem"
# }

#Create
@app.route('/create',methods=['POST'])
def create():
    data = request.get_json()
    Data.append(data)
    print(Data)
    return jsonify({
    "message":"success"
    }) 

@app.route('/read',methods=['GET'])
def read():
    return jsonify(Data)
    
@app.route("/update/<int:id>",methods=['PUT'])
def update(id):
    print(id)
    for item in Data:
        if item["id"] == id:
            print(item)
    return jsonify(Data)


if __name__ == "__main__":
    app.run(debug=True)

