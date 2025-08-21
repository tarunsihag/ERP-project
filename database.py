import sqlite3
import json
from typing import List, Dict, Any

class Database:
    def __init__(self, db_name="erp_database.db"):
        self.db_name = db_name
        self.init_database()
    
    def get_connection(self):
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL
            )
        ''')
        
        # Create employees table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                sales_count INTEGER DEFAULT 0,
                total_sales REAL DEFAULT 0.0
            )
        ''')
        
        # Create sales_orders table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sales_orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                employee_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                total_amount REAL NOT NULL,
                order_date TEXT DEFAULT (datetime('now')),
                FOREIGN KEY (product_id) REFERENCES products (id),
                FOREIGN KEY (employee_id) REFERENCES employees (id)
            )
        ''')
        
        # Insert sample data if tables are empty
        if cursor.execute("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
            sample_products = [
                ("Laptop", 999.99, 50),
                ("Mouse", 24.99, 100),
                ("Keyboard", 49.99, 75)
            ]
            cursor.executemany(
                "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
                sample_products
            )
        
        if cursor.execute("SELECT COUNT(*) FROM employees").fetchone()[0] == 0:
            sample_employees = [
                ("John Doe", "Sales"),
                ("Jane Smith", "Sales"),
                ("Mike Johnson", "HR")
            ]
            cursor.executemany(
                "INSERT INTO employees (name, department) VALUES (?, ?)",
                sample_employees
            )
        
        conn.commit()
        conn.close()
    
    def execute_query(self, query, params=()):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        conn.close()
    
    def fetch_all(self, query, params=()):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        results = cursor.fetchall()
        conn.close()
        return results
    
    def fetch_one(self, query, params=()):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        result = cursor.fetchone()
        conn.close()
        return result