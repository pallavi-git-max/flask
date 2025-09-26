from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "mysecretkey"   # required for sessions

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = None
    expression = None

    if request.method == "POST":
        # POST method (form submission)
        num1 = float(request.form.get("num1", 0))
        num2 = float(request.form.get("num2", 0))
        operation = request.form.get("operation")

    else:
        # GET method (URL query)
        num1 = request.args.get("num1", type=float)
        num2 = request.args.get("num2", type=float)
        operation = request.args.get("operation")

    if num1 is not None and num2 is not None and operation:
        if operation == "add":
            result = num1 + num2
            expression = f"{num1} + {num2} = {result}"
        elif operation == "sub":
            result = num1 - num2
            expression = f"{num1} - {num2} = {result}"
        elif operation == "mul":
            result = num1 * num2
            expression = f"{num1} × {num2} = {result}"
        elif operation == "div":
            if num2 != 0:
                result = num1 / num2
                expression = f"{num1} ÷ {num2} = {result}"
            else:
                expression = "Error: Division by zero"

        # Store in session (keep last 5 calculations)
        if "history" not in session:
            session["history"] = []
        history = session["history"]
        history.insert(0, expression)   # insert at beginning
        session["history"] = history[:5]   # keep only last 5

    return render_template("index.html", result=result, expression=expression)

@app.route("/history")
def history():
    history = session.get("history", [])
    return render_template("history.html", history=history)

if __name__ == "__main__":
    app.run(debug=True)
