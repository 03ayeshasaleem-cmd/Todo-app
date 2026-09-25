from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

todos = []

@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

@app.route("/")
def index():
    return render_template("index.html", todos=todos)

@app.route("/add", methods=["POST"])
def add_todo():
    todo = request.form.get("todo")
    if todo:
        todos.append(todo)
    return redirect(url_for('index'), code=303)

@app.route("/delete/<int:index>", methods=["POST", "GET"])
def delete_todo(index):
    if 0 <= index < len(todos):
        todos.pop(index)
    return redirect(url_for('index'), code=303)

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)