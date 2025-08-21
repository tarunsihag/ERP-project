from database import Database

class MiniERP:
    def __init__(self):
        self.db = Database()
    
    def display_products(self):
        print("\n--- Product Inventory ---")
        products = self.db.fetch_all("SELECT * FROM products")
        for product in products:
            print(f"ID: {product[0]}, Name: {product[1]}, Price: ${product[2]}, Stock: {product[3]}")
    
    def display_employees(self):
        print("\n--- Employees ---")
        employees = self.db.fetch_all("SELECT * FROM employees")
        for employee in employees:
            print(f"ID: {employee[0]}, Name: {employee[1]}, Department: {employee[2]}, "
                  f"Sales Count: {employee[3]}, Total Sales: ${employee[4]}")
    
    def display_orders(self):
        print("\n--- Sales Orders ---")
        orders = self.db.fetch_all('''
            SELECT so.id, p.name, e.name, so.quantity, so.total_amount, so.order_date
            FROM sales_orders so
            JOIN products p ON so.product_id = p.id
            JOIN employees e ON so.employee_id = e.id
        ''')
        for order in orders:
            print(f"Order #{order[0]}: {order[2]} sold {order[3]} {order[1]}(s) for ${order[4]} on {order[5]}")
    
    def create_sale(self, product_id, employee_id, quantity):
        # Check product availability
        product = self.db.fetch_one("SELECT * FROM products WHERE id = ?", (product_id,))
        if not product:
            print("Error: Product not found!")
            return False
        
        if product[3] < quantity:
            print(f"Error: Not enough stock. Only {product[3]} available!")
            return False
        
        # Calculate total amount
        total_amount = product[2] * quantity
        
        # Update product stock
        self.db.execute_query(
            "UPDATE products SET stock = stock - ? WHERE id = ?",
            (quantity, product_id)
        )
        
        # Update employee sales record
        self.db.execute_query(
            "UPDATE employees SET sales_count = sales_count + 1, total_sales = total_sales + ? WHERE id = ?",
            (total_amount, employee_id)
        )
        
        # Record the sale
        self.db.execute_query(
            "INSERT INTO sales_orders (product_id, employee_id, quantity, total_amount) VALUES (?, ?, ?, ?)",
            (product_id, employee_id, quantity, total_amount)
        )
        
        print(f"Sale recorded successfully! Total amount: ${total_amount}")
        return True
    
    def add_product(self, name, price, stock):
        self.db.execute_query(
            "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
            (name, price, stock)
        )
        print(f"Product '{name}' added successfully!")
    
    def add_employee(self, name, department):
        self.db.execute_query(
            "INSERT INTO employees (name, department) VALUES (?, ?)",
            (name, department)
        )
        print(f"Employee '{name}' added successfully!")

def main():
    erp = MiniERP()
    
    while True:
        print("\n=== Mini ERP System ===")
        print("1. View Products")
        print("2. View Employees")
        print("3. View Sales Orders")
        print("4. Record a Sale")
        print("5. Add Product")
        print("6. Add Employee")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ")
        
        if choice == "1":
            erp.display_products()
        elif choice == "2":
            erp.display_employees()
        elif choice == "3":
            erp.display_orders()
        elif choice == "4":
            try:
                product_id = int(input("Enter Product ID: "))
                employee_id = int(input("Enter Employee ID: "))
                quantity = int(input("Enter Quantity: "))
                erp.create_sale(product_id, employee_id, quantity)
            except ValueError:
                print("Error: Please enter valid numbers!")
        elif choice == "5":
            name = input("Enter product name: ")
            price = float(input("Enter product price: "))
            stock = int(input("Enter initial stock: "))
            erp.add_product(name, price, stock)
        elif choice == "6":
            name = input("Enter employee name: ")
            department = input("Enter department: ")
            erp.add_employee(name, department)
        elif choice == "7":
            print("Thank you for using Mini ERP. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()