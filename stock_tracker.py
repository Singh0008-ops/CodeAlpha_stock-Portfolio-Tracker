

stock_prices = {
    "AAPL" : 180,
    "TSLA" : 250,
    "GOOGL" : 150,
    "MSFT" : 420,
    "AMZN" : 200
    
    }

portfolio = {}

def display_menu():
    
    print("\n======================================")
    print("       stock portfolio trakcker         ")
    print("========================================")

    print("1. Add stock ")
    print("2. view portfolio ")
    print("3. calcultate total investment ")
    print("4. save portfolio to file ")
    print("5. exit ")


    print("\n=======================================")
    
def add_stock():
    print("\n Available stocks :  ")
    
    for stock, price in stock_prices.items():
        print(f"{stock} : Rs.{price}")
        
    stock_name = input("\nEnter your stock symbl : ").upper()
    
    
    if stock_name in stock_prices:
        quantity = int(input("Enter your quantity: "))
        
        if quantity > 0:
            
            if stock_name in portfolio:
                portfolio[stock_name] += quantity
            else:
                portfolio[stock_name] = quantity
                
            print("\n Stock added successfully ")
        else:
            print("\nquantity must be greater than zero ")
    else:
        print("stock not available")

def view_portfolio():
    
    if not portfolio:
        print("\n your portfolio is empty. ")
        
    else:
        
        
        print("======= your portfolio ============")   
        
        print(f"{'stock':<15}{'quantity':<15}{'price':<15}{'total':<15}")
        
        for stock, quantity in portfolio.items():
            
            price = stock_prices[stock]
            total = price * quantity
            
            print(f"{stock:<15}{quantity:<15}{price:<15}{total:<15}")
         
    
    
def calculate_investment():
    
    total_investment = 0
    
    for stock, quantity in portfolio.items():
        
        price = stock_prices[stock]
        total_investment += price * quantity
        
    print("\n=======================")
    print(f"total investment : Rs.{total_investment}")
    print("=========================")
    
    
def save_portfolio():
    
    with open("portfolio.txt", "w") as file:
        
        file.write("STOCK PORTFOLIO REPORT \n")
        file.write("========================\n")
        
        
        for stock, quantity in portfolio.items():
            
            price = stock_prices[stock]
            total = price * quantity 
            
            file.write(
                f"{stock} | Quantity: {quantity} | "
                f"price: {price} | Total: {total}\n"
            )    
        
    print("\n your portfolio file saved successfully!")
    
while True:
    
    display_menu()
    
    choice = input("\nEnter your choice : ")
    
    if choice == "1":
        add_stock()
        
    elif choice == "2":
        view_portfolio()
    
    elif choice == "3":
        calculate_investment()
    
    elif choice == "4":
        save_portfolio()
    
    elif choice == "5":
        
        print("\nThank you for using Stock portfolio Tracker!")
        
        break
    else:
        
        print("\nChoice is invalid!!! please try again")