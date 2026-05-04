from flask import Flask, render_template
from symmetric import symmetric_bp
from encoding import encoding_bp
from hashing import hashing_bp

app = Flask(__name__, template_folder="../templates")

# register blueprints
app.register_blueprint(symmetric_bp)
app.register_blueprint(encoding_bp)
app.register_blueprint(hashing_bp)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
