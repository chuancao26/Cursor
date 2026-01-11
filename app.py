from flask import Flask, render_template, request
import os
from calculator import calculate
from analisis import analyze_data

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculator', methods=['GET', 'POST'])
def calculator():
    result = None
    if request.method == 'POST':
        num1 = request.form.get('num1')
        num2 = request.form.get('num2')
        op = request.form.get('operation')
        result = calculate(op, num1, num2)
    return render_template('calculator.html', result=result)

@app.route('/fizzbuzz')
def fizzbuzz():
    output = []
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            output.append("FizzBuzz")
        elif i % 3 == 0:
            output.append("Fizz")
        elif i % 5 == 0:
            output.append("Buzz")
        else:
            output.append(i)
    return render_template('fizzbuzz.html', output=output)

@app.route('/analysis')
def analysis():
    csv_path = os.path.join(os.path.dirname(__file__), 'data.csv')
    results = analyze_data(csv_path)
    return render_template('analysis.html', results=results)

if __name__ == '__main__':
    app.run(debug=True)
