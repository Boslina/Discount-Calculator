# Question 1

# Function to calculate discounted price
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price 
# Using fixed values
price = 1000
discount_percent = 20

# Call the function and print the result
final_price = calculate_discount(price, discount_percent)
print(f"Final price: {final_price}")

# Question 2
# Prompt the user for input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))

    # Calculate final price
    final_price = calculate_discount(original_price, discount_percentage)

    # Output result
    if discount_percentage >= 20:
        print(f"Final price after discount: {final_price:.2f}")
    else:
        print(f"No discount applied. Final price: {final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values for price and discount percentage.")
