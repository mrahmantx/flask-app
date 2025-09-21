
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, Flask!"


# Greet user by name
@app.route('/greet/<name>')
def greet(name):
    return f"Hello, {name}!"

# Add two numbers from query params: /add?a=1&b=2
@app.route('/add')
def add():
    try:
        a = float(request.args.get('a', 0))
        b = float(request.args.get('b', 0))
        return jsonify({'result': a + b})
    except (TypeError, ValueError):
        return jsonify({'error': 'Invalid input'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5001,  host='0.0.0.0')