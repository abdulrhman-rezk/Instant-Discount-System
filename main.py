def main():
    discount = 0.0
    print("Hello")
    base_price = float(input("Enter the base price of the item: "))
    
    if base_price <= 0:
        print("invalid price")
        return

    if base_price < 100:
        discount = 0
    elif base_price >= 100 and base_price < 500:
        discount = 0.10
    else:
        discount = 0.20

    
    final_price = base_price - (base_price * discount)

    print(f"""you got discount {discount}
your final price after discount is {final_price}""")

main()