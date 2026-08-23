from flask import Flask, render_template, request, redirect

app = Flask(__name__)

todos = []


@app.route("/")
def index():
    return render_template("index.html", todos=todos)


@app.route("/add", methods=["POST"])
def add_todo():
    todo = request.form.get("todo")

    if todo:
        todos.append(todo)

    return redirect("/")


@app.route("/delete/<int:index>")
def delete_todo(index):
    if 0 <= index < len(todos):
        todos.pop(index)

    return redirect("/")


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
