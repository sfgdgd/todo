from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# 🔵 MySQL connection config
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="flask_todo"
)

cursor = db.cursor(dictionary=True)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task = request.form["task"]

        cursor.execute(
            "INSERT INTO todos (task) VALUES (%s)",
            (task,)
        )
        db.commit()
        return redirect(url_for("index"))

    cursor.execute("SELECT * FROM todos")
    todos = cursor.fetchall()

    return render_template("index.html", todos=todos)


@app.route("/delete/<int:id>")
def delete(id):
    cursor.execute("DELETE FROM todos WHERE id = %s", (id,))
    db.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
