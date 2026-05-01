from flask import Flask, render_template, request, redirect, url_for, flash
import pyodbc

app = Flask(__name__)
app.secret_key = 'library-system'

# Database connection
def get_db_connection():
    server = 'DESKTOP-R3998AC\SQLEXPRESS'
    database = 'LibraryDB'
    connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};Trusted_Connection=yes;'
    return pyodbc.connect(connection_string)

# Home page - View books
@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Books")
    books = cursor.fetchall()
    conn.close()
    return render_template('index.html', books=books)

# Add book
@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        category = request.form['category']
        price = request.form['price']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Books (Title, Author, Category, Price) VALUES (?, ?, ?, ?)",
                       (title, author, category, price))
        conn.commit()
        conn.close()
        flash("Book Added Successfully!")
        return redirect(url_for('index'))
    return render_template('add_book.html')

# Edit book
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_book(id):
    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        category = request.form['category']
        price = request.form['price']

        cursor.execute("UPDATE Books SET Title=?, Author=?, Category=?, Price=? WHERE BookID=?",
                       (title, author, category, price, id))
        conn.commit()
        conn.close()
        flash("Book Updated Successfully!")
        return redirect(url_for('index'))

    cursor.execute("SELECT * FROM Books WHERE BookID=?", id)
    book = cursor.fetchone()
    conn.close()
    return render_template('edit_book.html', book=book)

# Delete book
@app.route('/delete/<int:id>')
def delete_book(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Books WHERE BookID=?", id)
    conn.commit()
    conn.close()
    flash("Book Deleted Successfully!")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)