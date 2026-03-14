from flask import Flask, render_template, request
from macro_processor import process_macro

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():

    result = None
    code = ""

    if request.method == "POST":

        code = request.form.get("code")

        if code:
            result = process_macro(code)

    return render_template("index.html", result=result, code=code)


if __name__ == "__main__":
    app.run(debug=True)