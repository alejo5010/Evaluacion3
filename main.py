# app.py
from flask import Flask, render_template, request

app = Flask(__name__)

# 1. RUTA PRINCIPAL (Menú)

@app.route('/')
def index():
     return render_template('index.html')

# 2. EJERCICIO 1: Notas
@app.route('/ejercicio1', methods=['GET', 'POST']) # <--- agregar el  GET y POST no olvidar
def ejercicio1():
    if request.method == 'POST':
        try:
            nota1 = int(request.form['nota1'])
            nota2 = int(request.form['nota2'])
            nota3 = int(request.form['nota3'])
            asistencia = int(request.form['asistencia'])

            # calculo 1: Promedio de notas revisar que no sea texto
            promedio = round((nota1 + nota2 + nota3) / 3)

            # condicion 1: promedio >= 40
            condicion_promedio = promedio >= 40

            # condicion 2: asistencia >= 75%
            condicion_asistencia = asistencia >= 75

             # regla  solo si se cumplen AMBAS condiciones revisar material y tutoria
            if condicion_promedio and condicion_asistencia:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

            # Retorna la misma plantilla con los datos de resultado
            return render_template(
                'Ejercicio1.html',
                promedio=promedio,
                asistencia=asistencia,
                estado=estado,
                show_result=True
            )
        except ValueError:

            return render_template('Ejercicio1.html', error="Error: Ingrese valores numéricos válidos.", show_result=False)


    return render_template('Ejercicio1.html', show_result=False)


# 3. EJERCICIO 2: Nombre más Largo

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
      if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        nombres_con_longitud = [
            (nombre1, len(nombre1)),
            (nombre2, len(nombre2)),
            (nombre3, len(nombre3))
        ]

        mas_largo_tuple = max(nombres_con_longitud, key=lambda item: item[1])

        nombre_mas_largo = mas_largo_tuple[0]
        cantidad_caracteres = mas_largo_tuple[1]

        return render_template(
            'Ejercicio2.html',
            nombre_mas_largo=nombre_mas_largo,
            cantidad_caracteres=cantidad_caracteres,
            show_result=True
        )

      return render_template('Ejercicio2.html', show_result=False)


# INICIO DE LA APLICACIÓN

if __name__ == '__main__':
    # Ejecuta el servidor
    app.run(debug=True)