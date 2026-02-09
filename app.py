from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]
        return redirect(url_for("thankyou", name=name, email=email, message=message))
    return render_template("form.html")

@app.route("/thankyou")
def thankyou():
    name = request.args.get("name")
    email = request.args.get("email")
    message = request.args.get("message")
    return render_template("thankyou.html", name=name, email=email, message=message)

if __name__ == "__main__":
    app.run(debug=True)
