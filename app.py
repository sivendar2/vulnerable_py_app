from flask import Flask, request, render_template_string
from db import query_users
import os

app = Flask(__name__)

# SQL Injection
@app.route("/users")
def get_users():
    username = request.args.get("username")
    # ❌ vulnerable: concatenating user input into SQL
    sql = f"SELECT * FROM users WHERE username = '{username}'"
    return {"results": query_users(sql)}

# Command Injection
@app.route("/ping")
def ping():
    ip = request.args.get("ip")
    # ❌ vulnerable: user-controlled command
    os.system(f"ping -c 1 {ip}")
    return {"status": "pinged"}

# Path Traversal
@app.route("/read")
def read_file():
    filename = request.args.get("file")
    with open(f"./uploads/{filename}", "r") as f:
        return {"content": f.read()}

# XSS
@app.route("/hello")
def hello():
    name = request.args.get("name", "Guest")
    # ❌ vulnerable: no escaping
    return render_template_string(f"<h1>Hello {name}!</h1>")

if __name__ == "__main__":
    app.run(debug=True)
