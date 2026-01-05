# Import
from flask import Flask, render_template,request, redirect
from datetime import datetime


app = Flask(__name__)

# Página de contenidos en ejecución
@app.route('/')
def index():
    return render_template('index.html')


# Habilidades dinámicas
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_html = request.form.get('button_html')
    button_db = request.form.get('button_db')
    return render_template('index.html', button_python=button_python, button_discord=button_discord, button_html=button_html, button_db=button_db)
    


@app.route('/feedback', methods=['POST'])
def feedback():
    print(f"se esta usando estp")
    email = request.form['email']  # Extrae el valor del campo 'email' del formulario

    text = request.form['text']  # Extrae el valor del campo 'text' del formulario

    # Aquí puedes agregar la lógica para manejar el feedback, como guardarlo en la base de datos o enviarlo por correo electrónico
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("feedback.txt", "a", encoding="utf-8") as file:
        file.write(f"Fecha: {fecha}\n")
        file.write(f"Email: {email}\n")
        file.write(f"Mensaje: {text}\n")
        file.write("-" * 40 + "\n")

    print(f"Feedback recibido de {email}: {text}")

    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)