from flask import Flask, request , jsonify
app = Flask(__name__)

@app.route('/add', methods=['GET'])
def add_nums():
    num1 = float(request.args.get("num1"))
    num2 = float(request.args.get('num2'))

    result = num1 + num2

    return jsonify({"result": result})

app.run()

#http://127.0.0.1:5000/add?num1=5&num2=10
