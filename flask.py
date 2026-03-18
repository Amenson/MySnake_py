from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Bienvenue sur le site!"

@app.route('/about')
def about():
    return "À propos de cette application"

@app.route('/contact')
def contact():
    return "Contactez-nous!"

@app.route('/aide')
def aide():
    return "Page d'aide"

@app.route('/profile')
def profile():
    return "Page de profil utilisateur"

if __name__ == '__main__':
    app.run(debug=True)