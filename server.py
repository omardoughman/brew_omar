from flask import Flask, send_file

app = Flask(__name__)

@app.route("/packages/<name>")
def get_package(name):
    return send_file(f"./packages/{name}.whl")

app.run(port=5000)
