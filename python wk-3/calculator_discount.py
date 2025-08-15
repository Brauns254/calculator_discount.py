def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount = price * (discount_percent / 100)
        final_price = price - discount
        return final_price
    return price

try:
    original_price = float(input("Enter the original price: "))
    discount_percentage = float(input("Enter the discount percentage: "))
    
    final_price = calculate_discount(original_price, discount_percentage)

    if discount_percentage >= 20:
        print(f"final price after {discount_percentage}% discount: ${final_price:.2f}")
    else:
        print(f"No discount applied(less than 20%). Final price: ${final_price:.2f}")

except ValueError:
    print("Please enter valid numerical value for the price and discount percentage.")