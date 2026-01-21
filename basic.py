from flask import Flask,jsonify,request

app=Flask(__name__)

@app.route("/login",methods=['POST'])
def login():
    data=request.get_json()
    u=data['user']
    p=data['pass']
    if u=="shifa" and p=="123" :
        return jsonify({'message':'login successful'})
    else:
        return jsonify({'message':'login not  successful'})
  
if __name__ == "__main__":
    app.run(debug=True)