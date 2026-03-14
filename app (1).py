from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

# Initialize Flask app
app = Flask(__name__)

# Traditional MySQL connection using mysql-connector-python
def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="aRV@6t4&2",
        database="todo"
    )
    return conn

# Create the todos table if it doesn't exist
def initialize_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS todo (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(100) NOT NULL,
            description VARCHAR(200)
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

# Route for the home page
@app.route('/')
def home():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM todo")
    todos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("index.html", todos=todos)

# Route to add a new todo
@app.route('/add', methods=['POST'])
def add_todo():
    title = request.form['title']
    description = request.form['description']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO todo (title, description) VALUES (%s, %s)", (title, description))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('home'))

# Route to delete a todo
@app.route('/delete/<int:id>')
def delete_todo(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM todo WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('home'))

if __name__ == '__main__':
    initialize_db()
    app.run(debug=True)