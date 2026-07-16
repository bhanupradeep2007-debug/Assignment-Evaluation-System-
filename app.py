from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from werkzeug.utils import secure_filename
import os
import config

app = Flask(_name_)

app.config["MYSQL_HOST"] = config.MYSQL_HOST
app.config["MYSQL_USER"] = config.MYSQL_USER
app.config["MYSQL_PASSWORD"] = config.MYSQL_PASSWORD
app.config["MYSQL_DB"] = config.MYSQL_DB
app.config["UPLOAD_FOLDER"] = config.UPLOAD_FOLDER

mysql = MySQL(app)

# ------------------------
# Student Login
# ------------------------
@app.route('/login', methods=['POST'])
def login():
    data = request.json
username = data['username']
password = data['password']

cur = mysql.connection.cursor()
cur.execute(
"SELECT * FROM students WHERE username=%s AND password=%s",
(username, password)
)
user = cur.fetchone()
cur.close()

if user:
    return jsonify({"message": "Login Successful"})
return jsonify({"message": "Invalid Username or Password"}), 401

# ------------------------
# Upload Assignment
# ------------------------
@app.route('/upload', methods=['POST'])
def upload():
    title = request.form['title']
file = request.files['file']

filename = secure_filename(file.filename)
filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
file.save(filepath)

cur = mysql.connection.cursor()
cur.execute(
"INSERT INTO assignments(title,file_path,status) VALUES(%s,%s,%s)",
(title, filepath, "Pending")
)
mysql.connection.commit()
cur.close()

return jsonify({"message": "Assignment Uploaded Successfully"})

# ------------------------
# View Assignments
# ------------------------
@app.route('/assignments', methods=['GET'])
def assignments():
    cur = mysql.connection.cursor()
cur.execute("SELECT * FROM assignments")
rows = cur.fetchall()
cur.close()

data = []
for row in rows:
    data.append({
"id": row[0],
"title": row[1],
"file": row[2],
"status": row[3]
})

return jsonify(data)

# ------------------------
# Evaluate Assignment
# ------------------------
@app.route('/evaluate/', methods=['POST'])
def evaluate(id):
    data = request.json
marks = data['marks']
feedback = data['feedback']

cur = mysql.connection.cursor()
cur.execute(
"UPDATE assignments SET marks=%s, feedback=%s, status=%s WHERE id=%s",
(marks, feedback, "Evaluated", id)
)
mysql.connection.commit()
cur.close()

return jsonify({"message": "Evaluation Completed"})

if _name_ == "_main_":
    app.run(debug=True)