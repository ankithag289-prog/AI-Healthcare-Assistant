from flask import Flask, render_template, request, redirect

app = Flask(__name__)

donors = []

@app.route("/")
def home():
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            return redirect("/dashboard")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/register", methods=["POST"])
def register():

    name = request.form["name"]
    blood = request.form["blood"]
    phone = request.form["phone"]

    donors.append({
        "name": name,
        "blood": blood,
        "phone": phone
    })

    return redirect("/dashboard")


@app.route("/search", methods=["POST"])
def search():

    blood = request.form["blood"]

    result = []

    for donor in donors:
        if donor["blood"].lower() == blood.lower():
            result.append(donor)

    return render_template("search.html", donors=result)

@app.route("/chat", methods=["POST"])
def chat():

    question = request.form["question"].lower()

    if "fever" in question:
        answer = "Fever is a temporary increase in body temperature. Drink plenty of water and consult a doctor if it is severe."

    elif "blood donation" in question:
        answer = "A healthy adult can donate blood every 3 months."

    elif "diabetes" in question:
        answer = "Diabetes is a condition in which blood sugar levels become high."

    else:
        answer = "Sorry, I don't know the answer to that question."

    return render_template("dashboard.html", answer=answer)
if __name__ == "__main__":
    app.run(debug=True)