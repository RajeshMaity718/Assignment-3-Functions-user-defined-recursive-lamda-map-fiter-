# Task 1: Price After Discount

def apply_discount(price, discount_percent=5):
   
    if discount_percent > 60:
        discount_percent = 60
    
    discount_amount = (price * discount_percent) / 100
    final_price = price - discount_amount
    
    return final_price



print(apply_discount(1000, 10))   
print(apply_discount(500))

# Task 2: Recursive Factorial

def factorial(n):
    
    if n < 0:
        return "Error: Negative number not allowed"
    
  
    if n == 0 or n == 1:
        return 1
    
   
    return n * factorial(n - 1)



print(factorial(5))
print(factorial(0))
print(factorial(-3))

# Task 3: Lambda Function - GST Calculator

gst = lambda price: price + (price * 18 / 100)

print(gst(100))   

final_price = lambda price, discount: (price + (price * 18 / 100)) - ((price + (price * 18 / 100)) * discount / 100)

print(final_price(100, 10)) 

    # Task 4: Using map() - Apply GST to List of Prices

prices = [100, 250, 400, 1200, 50]

gst = lambda price: price + (price * 18 / 100)

prices_with_gst = list(map(gst, prices))

print("Original prices:", prices)
print("Prices after GST:", prices_with_gst)

# Task 5: Using filter() - Filter Expensive Products

prices = [100, 250, 400, 1200, 50, 2000, 850]

greater_than_500 = list(filter(lambda x: x > 500, prices))
less_or_equal_500 = list(filter(lambda x: x <= 500, prices))

print("Prices greater than 500:", greater_than_500)
print("Prices less than or equal to 500:", less_or_equal_500)

# Task 6: Combined Utility Function

def process_prices(prices):
    discounted_prices = list(map(lambda x: x - (x * 10 / 100), prices))
    filtered_prices = list(filter(lambda x: x > 300, discounted_prices))
    
    return discounted_prices, filtered_prices

result = process_prices([100, 500, 900, 50, 750])

print("Discounted prices:", result[0])
print("Filtered prices:", result[1])

# Task 7: Mini Problem - Menu Using Functions

def add_price(prices_list, price):
    prices_list.append(price)

def get_average_price(prices_list):
    if len(prices_list) == 0:
        return 0
    return sum(prices_list) / len(prices_list)

def get_max_price(prices_list):
    if len(prices_list) == 0:
        return "No prices in list"
    return max(prices_list)

prices = []

while True:
    print("\nMenu")
    print("1 - Add price")
    print("2 - Show average price")
    print("3 - Show highest price")
    print("q - Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        price = float(input("Enter price: "))
        add_price(prices, price)
        print("Price added successfully")

    elif choice == "2":
        print("Average price:", get_average_price(prices))

    elif choice == "3":
        print("Highest price:", get_max_price(prices))

    elif choice == "q":
        print("Exiting program...")
        break

    else:
        print("Invalid choice")



print(final_price(100, 10))   # after 18% GST, then 10% discount
