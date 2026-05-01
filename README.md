# Library Book Management System

A Flask-based web application for managing a book inventory with a SQL Server backend.

## Features
*   **CRUD Operations**: Add, view, update, and delete book records.
*   **Data Fields**: Tracks Book ID, Title, Author, Category, and Price.
*   **Responsive UI**: Styled with CSS for a clean, professional look.

## Tech Stack
*   **Frontend**: HTML5, CSS3 (Custom Styles).
*   **Backend**: Python, Flask.
*   **Database**: Microsoft SQL Server.
*   **Library**: `pyodbc` for database connectivity.

## Project Structure
```text
LIBRARY_MANAGEMENT_SYSTEM/
│
├── static/
│   └── style.css          # UI Styling
├── templates/
│   ├── index.html         # Dashboard / Book List
│   ├── add_book.html      # Create Form
│   └── edit_book.html     # Update Form
└── app.py                 # Flask Application Logic
```

## Database Setup
Run the following SQL script to initialize the database:
```sql
CREATE DATABASE LibraryDB;
GO
USE LibraryDB;
CREATE TABLE Books (
    BookID INT IDENTITY(1,1) PRIMARY KEY,
    Title NVARCHAR(100) NOT NULL,
    Author NVARCHAR(100) NOT NULL,
    Category NVARCHAR(50) NOT NULL,
    Price DECIMAL(10,2) NOT NULL
);
```

## Installation
1.  **Install dependencies**: `pip install flask pyodbc`.
2.  **Configure Connection**: Update the `server` variable in `app.py` to match your SQL Server instance name.
3.  **Run Application**: Execute `python app.py`.
4.  **Access**: Open `[http://127.0.0.1:5000](http://127.0.0.1:5000)` in your browser.
