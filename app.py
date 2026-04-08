from flask import Flask, render_template, request, redirect

app = Flask(__name__)
tasks = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        task = request.form["task"]
        tasks.append({"task": task, "status": "Pending"})
    return render_template("index.html", tasks=tasks)

@app.route("/complete/<int:index>")
def complete(index):
    tasks[index]["status"] = "Completed"
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)