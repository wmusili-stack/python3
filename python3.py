def calculate_discount(price, discount_percent):
    if discount_percent >= 0.20:
        final_price = price * (1 - discount_percent)
        return final_price
    else:
        return price

# Example usage:
price = 2000
new_price = 1500
discount = price - new_price
discount_percent = discount / price

print(f"Discount: {discount_percent:.2%}")
final_price = calculate_discount(price, discount_percent)
print(f"Final price after discount check: {final_price}")


#Question 2 
def calculate_discount(price, discount_percent):
    if discount_percent >= 0.20:
        final_price = price * (1 - discount_percent)
        return final_price
    else:
        return price

# Prompt user for inputs
price = float(input("What's the price before the discount?: "))
discount_percent_input = float(input("What is your discount percentage?: "))

# Convert percentage to decimal
discount_decimal = discount_percent_input / 100

# Use the function
final_price = calculate_discount(price, discount_decimal)

print(f"Final price after discount check: {final_price}")
