
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/convert')
def convert():
    inr = float(request.args.get('inr'))
    return jsonify({"INR": inr, "USD": inr * 0.012})

app.run()


#http://127.0.0.1:5000/convert?inr=1000
