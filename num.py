from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
	return render_template('numero.html')

@app.route('/result', methods=["POST"])
def numeros_orde():
    number1 = float(request.form["number1"])
    number2 = float(request.form["number2"])
    number3 = float(request.form["number3"])

    numeros_orde = sorted([number1, number2, number3])

    return render_template('result.html', numeros_orde=numeros_orde)

if __name__ =='__main__':
	app.run(debug=True)