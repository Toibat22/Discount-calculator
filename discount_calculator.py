def calculate_discount(price, discount_percent):
    if discount_percent >= 20:  # apply discount
        return price - (discount_percent / 100) * price
        
    else: # no discount 
        return price
    
# prompt user input
original_price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# call the function
final_price = calculate_discount(original_price, discount_percent)

# print the result 
if  discount_percent >= 20:
    print(f"Final price after {discount_percent}% discount: {final_price:.1f}")
else:
    print(f"No discount applied. Price remains: {final_price:.1f}")



