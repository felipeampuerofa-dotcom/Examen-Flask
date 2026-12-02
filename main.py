from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        if edad >= 18:
            resultado = f"Hola {nombre}, eres mayor de edad."
        else:
            resultado = f"Hola {nombre}, eres menor de edad."
    return render_template('ejercicio1.html', resultado=resultado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = None
    if request.method == 'POST':
        n1 = float(request.form['n1'])
        n2 = float(request.form['n2'])
        n3 = float(request.form['n3'])
        promedio = (n1 + n2 + n3) / 3
        estado = "Aprobado" if promedio >= 4.0 else "Reprobado"
        resultado = f"Promedio: {promedio:.1f} - {estado}"
    return render_template('ejercicio2.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)