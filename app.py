from flask import Flask, render_template, request

app = Flask(__name__)

# Factores de actividad
activity_factors = {
    "sedentario": 1.2,
    "ligera": 1.375,
    "moderada": 1.55,
    "alta": 1.725
}

@app.route('/')
def inicio():
    return render_template('base.html')  

@app.route('/tmb', methods=['GET', 'POST'])
def calcular_tmb():
    if request.method == 'POST':
        peso = float(request.form['peso'])
        altura = float(request.form['altura'])
        edad = int(request.form['edad'])
        genero = request.form['genero']
        actividad = request.form['actividad']

        # Fórmula de Mifflin-St Jeor
        if genero == 'hombre':
            tmb = (10 * peso) + (6.25 * altura) - (5 * edad) + 5
        else:
            tmb = (10 * peso) + (6.25 * altura) - (5 * edad) - 161

        get = tmb * activity_factors[actividad]

        return render_template('resultado.html', tmb=round(tmb, 2), get=round(get, 2))

    return render_template('formulario.html')

if __name__ == '__main__':
    app.run(debug=True)




