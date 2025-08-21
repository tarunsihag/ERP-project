from erp_system import MiniERP

def test_erp():
    erp = MiniERP()
    
    print("Testing Mini ERP System...")
    
    # Display initial data
    print("\nInitial Products:")
    erp.display_products()
    
    print("\nInitial Employees:")
    erp.display_employees()
    
    # Test a sale
    print("\nTesting a sale...")
    erp.create_sale(1, 1, 2)  # Sell 2 laptops via employee 1
    
    # Display data after sale
    print("\nProducts after sale:")
    erp.display_products()
    
    print("\nEmployees after sale:")
    erp.display_employees()
    
    print("\nSales orders:")
    erp.display_orders()
    
    print("\nTest completed successfully!")

if __name__ == "__main__":
    test_erp()